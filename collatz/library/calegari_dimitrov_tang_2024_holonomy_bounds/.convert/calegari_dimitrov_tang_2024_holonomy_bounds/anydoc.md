THE LINEAR INDEPENDENCE OF 1, *ζ*(2), AND *L*(2*,χ−*3)

FRANK CALEGARI, VESSELIN DIMITROV, AND YUNQING TANG

Abstract. We prove the irrationality of the classical Dirichlet *L*-value 1 1 1 1 1 1
*L*(2*,χ−*3) = *−* + *−* + *−* +*....*
122242527282 The argument applies a new kind of arithmetic holonomy bound to a well- known construction of Zagier [Zag09]. In fact our work also establishes the Q-linear independence of 1*,ζ*(2) and *L*(2*,χ−*3). We also give a number of other applications of our method to other problems in irrationality.

Contents

1. Introduction 3
1.1. Dirichlet *L*-values3
1.2. Comparisons to the work of Ap´ery5
1.3. The paths to TheoremsAandC, and an outline of the paper9
2. The main arithmetic holonomy bound11
2.1. The algebraic case11
2.2. Denominators 12
2.3. A preview of the various holonomy bounds14
2.4. Variants of the Nevanlinna growth characteristic15
2.5. Arithmetic holonomy bounds, basic form16
2.6. Siegel’s *G*-functions17
2.7. Univalent holonomy bounds and an arithmetic characterization of the logarithm19
2.8. Arithmetic characterizations beyond the logarithm23
2.9. Overconvergence and univalent leaves25
2.10. First irrationality proofs27
2.11. The multivalent case: first new linear independence results29
2.12. How we prove holonomy bounds34
2.13. Refined methods36
3. Filtered evaluation modules and Functional Transcendence46
3.1. The evaluation module for Cartesian products46
3.2. Functional bad approximability50
3.3. Some explicit constructions of Hermite–Pad´e approximants54
# arXiv:2408.15403v2 [math.NT] 16 Sep 20244. Concentration of measure59

4.1. The Erd¨os–Tur´an bound60
4.2. The large deviations bound60
5. The cost of an integration62
6. The fine holonomy bound66
6.1. Horizontal integration70
6.2. The auxiliary construction72
6.3. The box principle step: proof of Lemma6.2.675
6.4. Seeding 76
6.5. Equidistribution77
6.6. Denominator arithmetic81
6.7. Proof of Theorem6.0.287
6.8. Completion of the proof of Theorem2.8.487
7. Convexity in Bost’s slopes method89

2 F. CALEGARI, V. DIMITROV, AND Y. TANG

7.1. Improvements from convexity91
7.2. A brief review of Bost’s slopes method94
7.3. The Bost–Charles bound97
7.4. The convexity enhancement of the Bost–Charles bound105
7.5. Binomial metrics: proof of Theorem7.1.13109
7.6. A further improvement113
7.7. On bypassing the Kolchin–Shidlovsky type theorems from § 3.2117
8. The finer holonomy bound with the Bost–Charles integral122
8.1. Comparison of the Bost–Charles and the Rearrangement integrals124
8.2. Proof of Theorem8.0.1129
8.3. The slopes method in Theorem6.0.2144
9. The relationship between *Y* (2) and *Y*0(2)146
10. Pure functions on P1∖ *{*0*,*1*, ∞}* and on P1∖ *{*0*,*4*, ∞}* 153
10.1. Five functions of type [1*,...,n*]2on P1∖ *{*0*,*1*, ∞}* 153
10.2. Added integrations156
10.3. The multiple polylogarithm ring156
11. Zagier’s sequences A and C 159
11.1. Definitions and basic properties159
11.2. The symmetrization of *H*(*x*)164
12. Functional Linear Independence164
12.1. Linear Independence of pure functions and Zagier functions167
13. Proof of the linear independence of 1*,ζ*(2), and *L*(2*,χ−*3)171
14. Products of two logarithms174
14.1. Hadamard products and Ap´ery limits176
14.2. The differential equation *L*(*GA*) = 0179
14.3. Linear Independence of pure functions and functions arising from *G* 184
14.4. Location of the singularities186
14.5. The proof of TheoremC187
15. Complements and further questions189
15.1. Comparison to the Siegel–Bombieri–Chudnovsky theory189
15.2. Integral holonomic modules193
15.3. Quantitative aspects of linear independence196
15.4. The structure ring196
15.5. Algorithmic Questions197
15.6. The Gelfond–Schnirelman topic198
15.7. A historical note and acknowledgments199 Appendix A. Choosing a contour199
A.1. Preliminaries on Lunes200
A.2. Gobbles 201
A.3. Slits 202
A.4. Combining multiple slits and lunes203
A.5. A contour for the *L*(2*,χ−*3) problem205
A.6. A contour for the logarithm problem205 Appendix B. A dynamic box principle206
B.1. Evaluation module207
B.2. Box principle 208
B.3. Diophantine analysis of the lowest order coefficient209 References 210

1. Introduction
1.1. Dirichlet *L*-values. The values of the Riemann zeta function *ζ*(*k*) for positive integers *k*, and more generally the Dirichlet *L*-values
X *∞* <u>χ(n)</u> *L*(*k,χ*) = *k* *n*=1 *n*

for quadratic characters *χ*, have long been a source of interest to mathematicians. Suppose that *χ* is a primitive quadratic character of conductor *D*, where we use the convention that the sign of *D* is the sign of *χ*(*−*1). Starting with work of Euler [Eul1735] and Dirichlet [Dir1837] (or even far before that in the special case of *D* = *−*4 and *k* = 1 [Roy90]), we know that, for positive integers *k*:  *√*  *π* *k* *·* <u>D ·</u> Q *×* *, k* even and *χ*(*−*1) = 1*,*  *√* *π* *k* <u>·</u> *−D ·* Q *×* *, k* odd and *χ*(*−*1) = *−*1*,* *L*(*k,χ*) *∈* (1.1.1)   *√×*  *D*log *|*Q *|* ∖ *{*1*}, k* = 1, *χ*(*−*1) = 1, and *D ̸*= 1*.*

Combined with Lindemann’s theorem [Lin1882] that *π* is transcendental and Weier- strass’s extension [Wei1885] to the transcendence of the natural logarithms of alge- braic numbers other than 0 or 1, one knows all of these values to be transcendental. The remaining *L*-values are far less well understood. Indeed, in the (approxi- mately) last 140 years since [Wei1885] only a *single* further explicit number *L*(*k,χ*) has been shown to be irrational, namely Ap´ery’s unexpected 1978 proof that *ζ*(3) is irrational [Ape79,vdP79,Coh78]. In this paper, we establish the irrationality of a new *L*-value *L*(*k,χ*); in some sense the “simplest” open case corresponding to *k* = 2 and the character *χ* = *χ−*3of smallest possible conductor:

Theorem A. *The period*

|∞||
|---|---|
|−3 n=0|2|
||1|
|1≥y≥x≥0|2 0|

X <u>1 1</u> *L*(2*,χ*) = 2 *−* = 0*.*7813024128964862968*...* (3*n* + 1) (3*n* + 2) ZZ Z <u>dxdy log(x)dx</u> = = *−* 2 *y*(1 + *x* + *x*) 1 + *x* + *x* *is irrational. More generally, the three periods* 1*,π²,L*(2*,χ−*3) *are linearly indepen-* *dent over* Q*.*

The formula above exhibits *L*(2*,χ−*3) as a period in the sense of Kontsevich– Zagier [KZ01]. There are a panoply of other more complicated expressions for *L*(2*,χ−*3) as an integral, or an infinite sum, for example, the following sum of hypergeometric type ([HPHP11, §3]): X *∞ n* <u>1 (4 − 15n)(−27)</u> *L*(2*,χ−*3) = 2 *,* 27 *n*=12*n* 3*n* *n³* *n n* or, more serendipitously, in terms of the sum of the inverse squares of the entries greater than one in Pascal’s triangle [Sta23]: <u>1</u> X <u>1</u> *L*(2*,χ−*3) = *−* + 2 *.* 3 *n>m>*0*n* *m*

*√* *πi/*3 <u>3</u> 2*πi/*3 The constant 3 3 *L*(2*,χ−*3)*/*4 = Im(Li₂(*e*)) = 2 *·*Im(Li₂(*e*)) = 1*.*014941*...* is the volume of the regular ideal hyperbolic tetrahedron (the one of the maximal volume), and is also the volume of the non-compact hyperbolic manifold with min- imal volume [Ada87] (the Gieseking manifold, whose orientable double cover is the complement of the figure 8 knot [Thu97]). It is an open problem to show that the volumes of hyperbolic 3-manifolds are not all rationally related (see [Thu82, Problem 23], and [Mil82,Mil83]). While our result does not have any direct impli- cations for this question, it is the first unconditional result to make contact with the arithmetic nature of these volumes. Another appearance of *L*(2*,χ−*3) is in Smyth’s formula [BZ20, Prop. 3.4] *√* Z 1Z1 <u>3 3</u>2*πis* 2*πit* *L*(2*,χ−*3) = *m*(1 + *x* + *y*) := log*|*1 + *e* + *e | dsdt* (1.1.2) 4*π*0 0

linking *L*(2*,χ−*3) to the *Mahler measure* of the simplest essentially bivariate poly- nomial 1 + *x* + *y*, or equivalently in the language of Diophantine and Arakelov geometry [Phi91,BGS94], to the canonical height of the subvariety 1 + *x* + *y* = 0 of the linear algebraic torus G²*m*. Unfortunately, while the nonvanishing Mahler measures of the integer univariate polynomials are all known to be transcendental by the Hermite–Lindemann–Weierstrass theorem [Her1874,Lin1882,Wei1885], our result has no direct bearing on the conjectured irrationality of any such canonical heights! (We do, incidentally, also prove the irrationality of the Mahler measure of the *rational* coefficients bivariate polynomial (1+*x*+*y*) 4 */*3, which is not a canonical height. This is in Theorem2.11.17.) An immediate consequence of TheoremAis the irrationality of the following X *∞* <u>1</u> values of the “trigamma” function *ψ₁*(*z*) = 2 = *ζ*(2*,z*): *n*=0 (*z* + *n*)

Corollary B. *The following numbers are irrational:*

1 1 1 1 *L*(2*,χ−*3) 2*π²* 2 + 2 + 2 + 2 +*...* = +*,* 1 4 7 10 2 27 1 1 1 1 *L*(2*,χ−*3) 2*π²* 2 + 2 + 2 + 2 +*...* = *−* +*,* 2 5 8 11 2 27 1 1 1 1 5*L*(2*,χ−*3) *π²* 2 + 2 + 2 + 2 +*...* = +*,* 1 7 13 19 8 18 1 1 1 1 5*L*(2*,χ−*3) *π²* 2 + 2 + 2 + 2 +*...* = *−* +*.* 5 11 17 23 8 18

Note that since *ψ₁*(*x* + 1) *− ψ₁*(*x*) + 1*/x²* = 0, it also follows from TheoremA (together with the fact that *ψ₁*(1) = *π²/*6 and *ψ₁*(1*/*2) = *π²/*2) that *ψ₁*(*n/*6) is irrational for any *n ∈* N*>*0. These are the first new irrationality results for *ψ₁* since Legendre’s proof in 1794 [Leg1794] that *π²* is irrational! As another application of what turns out to be exactly the same argument, we also prove the following irrationality result for certain products of two logarithms (see Theorem14.0.1in § 14).

<u>m 1</u> Theorem C. *Let m,n ∈* Z ∖ *{−*1*,*0*} be integers such that −* 1 *<* 6 *. Then* *n* 10 <u>1 1</u> log 1 + log 1 + *m n*

*is irrational. Moreover, for m ̸*= *n, the following are linearly independent over* Q*:*

1 1 1 1 1*,* log 1 +*,* log 1 +*,* log 1 + log 1 +*.* *m n m n*

1.2. Comparisons to the work of Ap´ery. Ap´ery’s proof [vdP79] consisted of finding an explicit sequence of rational approximations which converged “sufficiently quickly” to *ζ*(3) to prove that *ζ*(3) is irrational. Ever since Ap´ery’s result, consid- erable effort has been expended in searching for analogous sequences which demon- strate the irrationality of other *L*-values *L*(*k,χ*) beyond those of the form (1.1.1). Unfortunately, despite enormous efforts, no such sequences have ever been found.
1

In particular, in this paper, we do *not* find (directly) any new convergent sequences to *L*(2*,χ−*3). Instead, we show how one can exploit the arithmetic nature of *known* approximations (found by Ap´ery and others) in a more subtle way using both methods from transcendental number theory and complex analysis. In order to introduce our main idea, we begin with an exposition and then a reformulation of some of the key features of Ap´ery’s proof. The first remark to make is that Ap´ery’s proof uses very little number theory; indeed the only number theoretic input is a (weak form) of the prime number theorem and the following elementary lemma:

Lemma 1.2.1. *If there is a δ >* 0 *and a sequence of rational numbers pn/qn̸*= *β* *with qn→∞ such that*

<u>pn1</u> *β − <* 1+*δ* *n* = 1*,*2*,...,* *q* *n qn*

## then β is irrational.

This lemma is true even with the weaker hypothesis that *|β − pn/qn|* = *o*(1*/qn*). Ap´ery writes down a pair of power series *A*(*x*)*,B*(*x*) *∈* QJ*x*K and the linear combi- nation X *∞* *P* (*x*) = *B*(*x*) *− ζ*(3)*A*(*x*) = *x* *n* (*bn− ζ*(3)*an*)*.* *n*=0 The coefficients *an*and *bn*are rational numbers, and more precisely:

*an∈* Z*,* [1*,*2*,*3*,...,n*] 3 *b* *n∈* Z*.*

Here and throughout our paper, we follow the conventional notation [1*,*2*,...,n*] for the lowest common multiple of the first *n* integers. The prime number theorem determines the growth rate of these denominators:

## log[1,2,3,...,n] = n + o(n).

At the *√* same time, Ap´ery proves that *A*(*x*) (and *B*(*x*)) have radius *√* of conver- gence ( 2 *−* 1) 4 whereas *P* (*x*) has radius of convergence exactly ( 2 + 1) 4. Now one exploits the inequality *√* 4 log( 2 + 1) *>* 3 (1.2.2)

1One significant step which is not directly related to the irrationality of specific *L*-values is the theorem of Ball and Rivoal [Riv00,BR01] that infinitely many odd zeta values are irrational. One refinement by Zudilin [Zud01] proves that at least one of the values *ζ*(5), *ζ*(7), *ζ*(9) and *ζ*(11) is irrational.

to deduce, by Lemma1.2.1with *pn/qn*= *bn/an*and *√* <u>4 log( 2 + 1) − 3</u> *δ* = *√,* 4 log( 2 + 1) + 3

that *ζ*(3) *∈/* Q. There are a number of other situations where one can construct functions *A*(*x*), *B*(*x*) of a similar flavour so that a particular linear combination *P* (*x*) = *B*(*x*) *−* *ηA*(*x*) has extra convergence properties, and where *η* = *L*(*k,χ*) turns out to be the unique complex number characterized in this way. But the analogous inequal- ity (1.2.2) always seems to fail, 2 and one can draw no consequences about the arithmetic of the corresponding *L*-value. (For one particularly interesting study of sequences of the form considered by Ap´ery, see [Zag09]. In our proof of TheoremA, we will make a central use of some of the sequences (re-)discovered by Zagier in his search.) The starting point of our investigation is that, even when the analogue of (1.2.2) fails as it usually does, the functions *P* (*x*) arising in these constructions have more structure which has not previously been exploited. Ap´ery’s functions *A*(*x*) and *B*(*x*) turn out to satisfy a linear ordinary differential equation (ODE) with coefficients *√* in Z[*x*] which only has (regular) singular points at *x* = 0, *∞*, and ( 2 *±* 1) 4. The function *P* (*x*) arises as the unique (up to scalar) linear combination of the two dimensional space of solutions to this ODE which are holomorphic at 0 with the *√* additional property that it is also holomorphic at ( 2*−*1) 4. This implies that *√* *P* (*x*), for example, is not merely holomorphic on the disc of radius ( *√* 2 + 1) 4, but extends to a holomorphic function on all of C ∖ [( 2 + 1) 4 *, ∞*), or (more relevantly for our ultimate purposes, but less important for the introduction) to a function on the universal cover of 1 *√* 4 *√* 4 P ∖ *{*0*,* ( 2 *−* 1)*,* ( 2 + 1)*, ∞}* *√* which is holomorphic at *x* = 0 and overconverges beyond the first singularity ( *√* 2 *−*

1) 4. All Ap´ery uses is that *P* (*x*) is holomorphic on the disc of radius ( 2 + 1)
4. Now imagine an analogous situation where *A*(*x*) and *B*(*x*) are holomorphic (at *x* = 0) solutions to an ODE³ with regular singular points at 0, *∞* and a pair of real numbers 0 *< α < β*, and *P* (*x*) = *A*(*x*) *− ηB*(*x*) is a linear combination which is also holomorphic at *α*, but whose analytic continuation has a singularity at *β* and does not analytically continue to a meromorphic function at *x* = *β*. But now suppose — taking into account the denominators of *an*and *bn*— that the constant *β* is not large enough to imply that the corresponding convergents *pn/qn* satisfy Lemma1.2.1. Is there a way to exploit the fact that not only is *P* (*x*) a holomorphic function on the disc of radius *β*, but also extends to a holomorphic function on C ∖ [*β, ∞*) and on the universal cover of P¹ ∖ *{*0*,α,β, ∞}*? To make things simpler (too simple, in fact — we will return to the issue of the necessity of denominators), let us momentarily suppose that the *an*and *bn*are actually integers. To run Ap´ery’s proof scheme via Lemma1.2.1, it then would have sufficed that *β >* 1. Lemma1.2.1in this case has the following alternate formulation:

2except in one notable example found by Ap´ery himself with *η* = *ζ*(2). 3By this we mean: a *linear* ODE over Q(*x*), as always in this paper.

Lemma 1.2.3 (Simple Lemma). *An integer power series in* ZJ*x*K *that defines a* *holomorphic function on the disc |x| < R of a radius R >* 1 *is a polynomial.*

In our running example, if *β <* 1, we can deduce nothing from Lemma1.2.3, but we can still derive that *P* (*x*) is holomorphic on C ∖ [*β, ∞*). There is an entire subject devoted to more subtle extensions of Lemma1.2.3, beginning with the Theorem of Borel–P´olya [Ami75, Chapter 5], which allows one to make conclusions about *P* (*x*) *∈* ZJ*x*K from weaker analytic hypotheses than simply converging on a disc of sufficiently large radius. We recall (a special case of) this theorem now. If Ω *⊂* C is a simply connected open region containing 0, then, from the Riemann mapping theorem, there exists a biholomorphic map *φ* : D *→* Ω with *φ*(0) = 0. The map *φ* is unique up to biholomorphisms of the unit disc fixing 0, which are all given by rotations. In particular, the invariant *|φ* *′*

(0)*|* does not depend on the choice
of *φ*, and (by definition) is equal to the conformal radius *ρ*(Ω*,*0) of Ω at 0. The conformal radius of the disc D*R*= *D*(0*,R*) is equal to *R* (via the map *φ*(*z*) = *Rz*), but the conformal radius of any other Ω is strictly larger than the radius of the largest disc contained in Ω and centered at *z* = 0. We have:

Theorem 1.2.4 (Borel–P´olya, [P´ol1923]). *A power series P*(*x*) *∈* ZJ*x*K *that con-* *tinues analytically to a simply connected open region* 0 *∈* Ω *⊂* C *of conformal* *radius ρ*(Ω*,*0) = *|φ* *′*

(0)*| >* 1 *is necessarily a rational function: P*(*x*) *∈* Q(*x*)*.*
For example, the biholomorphic map <u>4βz</u> *φ* : D *→* C∖[*β, ∞*)*, z 7→* 2 (1 + *z*)

shows that C ∖ [*β, ∞*) has conformal radius *|φ* *′*

(0)*|* = 4*β*. It follows from Theo-
rem1.2.4in our imagined example above that *P* (*x*) is a rational function as soon as 4*β >* 1, contradicting the assumption that *P* (*x*) was not meromorphic at *β*, and implying that *η* is irrational. This is already clearly an improvement on the condition that *β >* 1. (The basic idea for this special case of P´olya’s theorem is sketched in Remark1.2.5at the end of this introduction.) Even beyond Theorem1.2.4(as we shall discuss in Section2below), there are algebraicity theorems of Andr´e and others with even weaker hypotheses that allow one to deduce that *P* (*x*) is algebraic over Q(*x*) (see [And04,And89] and [CDT21]), which can often be ruled out directly in practice for any particular *P* (*x*). The main thrust of our paper is in adapting and honing up the methods of Borel, P´olya, and Andr´e to fit into the Ap´ery irrationality proofs context. The algebraicity criteria as such do not apply, because the power series *A*(*x*) and *B*(*x*) of relevance to Ap´ery style proofs never (both) have integral coefficients. And indeed, when one introduces denominators (even of some controlled flavour), it turns out that algebraicity is no longer the right property to consider. To begin with, a theorem of Eisenstein [BG06, §11.4] states that the power series expansion of any algebraic function in Q(*x*) *∩* QJ*x*K has Z[1*/S*] coefficients for some *S ∈* N*>*0. But from the point of view of the various proofs of Borel’s theorem (and its variations), if *P* (*x*) *∈* ZJ*x*K, then so too are all of its powers; but if *P* (*x*) has denominators, then the powers of *P* (*x*) typically have *worse* denominators. An example to keep in mind is X *∞* <u>x</u> *n* *−*log(1 *− x*) =*.* *n*=1 *n*

This function has the property that multiplication by [1*,*2*,*3*,...,n*] (of order *e* *n* ) simultaneously clears the denominators of the first *n* coefficients. But in order to clear the denominators of the first *n* coefficients of log *m* (1*− x*), one has to multiply by a denominator of order <u>1 1</u>
[1*,*2*,...,n*]*×*[1*,...,n/*2]*×···×*[1*,...,n/m*] = exp *n* 1 + +*...* + + *o*(*n*)*.*
2 *m*

Here and throughout the paper by [1*,*2*,*3*,...,bn*] for *b ∈* R *>*0 we mean by abuse of notation [1*,*2*,*3*,..., ⌊bn⌋*]. On the other hand, *differentiation* does preserve the property of controlled denominator growth. Hence, instead of an algebraicity the- orem, one should expect an *arithmetic holonomy* bound, where one bounds the dimension of a Q(*x*)-vector space generated by functions with certain denominator growth and analytic properties, and which is closed under differentiation. This in particular implies that, in the appropriate generalization of the Borel–P´olya con- ditions, the *solutions* — a precise formulation is given by Corollary2.6.1, to be discussed in detail in the next section — are *G*-functions in the sense of Siegel (see [Zan14] and [DGS94, §VIII.1], see also Definition15.1.1). Moreover, one can hope to give a — good enough — explicit bound on the order of the *G*-function (that is, the rank of the Q(*x*)-module generated by *G* and its derivatives), which — in a given situation — contradicts the structure of some explicit approximation function *P* (*x*) = *B*(*x*) *− ηA*(*x*). When this is achieved, the ultimate contradiction is in the supposition that *P* (*x*) *∈* QJ*x*K, that is that *η ∈* Q. These arithmetic holonomy bounds are ultimately the main concern of this paper, and we take up a detailed introduction to them in our next section § 2.

Remark 1.2.5. In a very special case, a hint in this direction has been previ- ously proposed (although without any application to a new irrationality proof) by Zudilin [Zud17], who isolated a condition on the linear forms *cn*= P*bn− ηan*which *∞ n* implies an analytic continuation of the generating function *P* (*x*) =*n*=0*cnx* to a slit plane C ∖ [*β, ∞*). Whereas Ap´ery’s use of the convergence radius focused on the decay rate *β* *−n*+*o*(*n*) of the coefficients *cn*, Zudilin highlights the improved decay rate *−n²*+*o*(*n²*) *n* (4*β*) of the sequence of *Hankel determinants* det(*ci*+*j*)*i,j*=0; this is indeed a well-known consequence [P´ol28,Pom69] of the analyticity of *P* (*x*) on C ∖ [*β, ∞*). The latter is in fact closely linked to the proof of Theorem1.2.4in this particular case of Ω = C ∖ [*β, ∞*) with *β >* 1*/*4: if all *cn∈* Z, the Hankel determinants are also rational integers, therefore they vanish from some point onward if they decay at an exponential rate smaller than one, and finally this means *P* (*x*) *∈* Q(*x*) by the rationality criterion of Kronecker. Quantifying the denominator of the Hankel determinant in the case *cn∈* Q leads as well to Zudilin’s determinantal criterion for *η /∈* Q. See § 2.7.7for a precise formulation and a generalization. *△*

Remark 1.2.6 (A remark on exposition). We take the point of view that the readership of this paper might include mathematicians not familiar with either the details of our previous paper [CDT21] or the methods of Diophantine analysis more broadly. At the risk of interrupting the flow of the exposition, we have included a number of expositional asides denoted by “basic remarks” throughout the paper which are intended to help orient the reader less familiar with this material; the expert should feel free to skip over these.

Remark 1.2.7 (A remark on notation). We shall use N = *{*0*,*1*,*2*,...}* to denote the natural numbers with zero, and N*>*0to denote the positive integers. Depending

on the context, P¹ will signify either a scheme isomorphic to Proj Z[*T₀,T₁*] (the projective line over Z), or the complex manifold P¹(C) of its C-valued points (the Riemann sphere with coordinate *z* := *T₀/T₁*, elsewhere commonly denoted Cb or CP¹). A similar ambiguity is adopted for the modular stacks *Y₀*(2) and *Y* (2). The complex disc *D*(0*,R*) of radius *R ∈* (0*, ∞*] in the relevant coordinate (always clear by the context, but most frequently denoted *z*) will be denoted by D*R*, and we shall write D := D₁ for the unit radius disc and D for its closure in C. The unit circle *∂*D = *{e²* *πiθ* : *θ ∈* [0*,*1]*}* is denoted T and its uniform measure *dθ* is denoted *µ*Haar. For a connected complex manifold *M*, we shall denote by *O*(*M*) and *M*(*M*), respectively, the ring of holomorphic functions the field of meromorphic functions on *M*. The notation *O*(D) and *M*(D) is used for the corresponding functions on some unspecified open neighborhood of the closed unit disc D *⊂* C. Throughout our paper, we will usually write *q* := *e* *πiτ* for *τ* belonging to the upper half plane H, although we will occasionally write *q* = *e²* *πiτ*. (As noted in [CDT21], this is forced upon us by historical convention, but we always use the first choice unless explicitly stated otherwise.) By a mild and harmless notational abuse, the *modular lambda function* !4 X2 *q* *n /*4

|||∞|
|---|---|---|
|n∈1+2Z|4 n /4|n=1|
|n∈2Z|||

Y *∞* 2*n* 8 <u>1 + q</u> *λ*(*q*) :=! = 16*q* 2*n−*1 : H *→* C ∖*{*0*,*1*}, {q* = 0*}7→* 0 X21 + *q* *q*

(1.2.8) will be written in the cusp-filling coordinate *q ∈* D := *{|q| <* 1*}* rather than *τ* = log(*q*)*/*(*πi*). The letter *e* is generally reserved for the Euler constant *e ≈*

2*.*718281. Finally, we admit a minor notational abuse by adopting the convention of writing *X* ∖ *{A,B}* := *X* ∖ (*A∪B*) for any subsets *A* and *B* of a set *X*.
1.3. The paths to TheoremsAandC, and an outline of the paper. The following leitfaden (Figure1.3.0) gives in summary the logical structure of our paper. Here the pair of dotted lines indicates that there are two alternate paths to TheoremsAandC, either through § 6(by multivariable methods, based on measure concentration) or § 7(by single variable methods, based on some Arakelov theory and Bost’s inequality on evaluation heights). We also omit § B, which is most closely related (though there is no dependency in either direction) to § 7. There could be some (modest) economy if we restricted ourselves to the shortest possible proof of TheoremA. However, with a view to both future developments and applications, we felt it was better to include all these new ideas. In many ways this reflects our experience with our previous paper [CDT21] which included three proofs of the main holonomicity theorem [CDT21, Theorem 2.0.1]. One of the referees of that paper recommended removing one particular proof of this theorem whose ideas subsequently proved essential for the advances in this paper. We now very briefly outline the paper. Section § 2is mainly introductory, al- though §§ 2.5–2.11present a basic form of our main results (which will not be proved until § 6) together with some applications, and §§ 2.12–2.13outlines our approach to proving holonomy bounds, which is followed up in precise detail in § 3,

§§ 2.9,2.12,2.13 § 3 § 4 § 5

§ 6 § 7 § 8 § 10 § 9

Theorem2.5.1 Theorem7.0.1 Theorem6.0.2 Theorem7.1.6 § 12 § 11

§§ 2.7,2.8,2.10,2.11 § A.5 § 13, TheoremA, § 14, TheoremC § A.6

§ A

Figure 1.3.0. Leitfaden: paths to TheoremsAandC

with elements of functional transcendence theory. In § 3, we also include some further exposition of related material in its proper historical context, intended to help place our ideas into a broader context. In § 4, we collect some basic facts concerning large deviations and the concentration of measure phenomenon in high dimensions. In § 5, we introduce the idea (possibly counterintuitive in light of the discussions in § 2) that it can sometimes be useful to integrate our putative functions despite introducing new denominators. Also included are some technical computations related to extra denominators arising from integrations, which follow from the prime number theorem. In § 6, we prove our first main holonomy bound Theorem6.0.2. In § 7, based on the work of Bost and Charles [BC22], we prove our second main holonomy bound (or more precisely, several closely related bounds) using Bost’s slopes method framework. In particular, Theorem7.0.1is essentially the bound of Bost–Charles in [BC22] incorporated with our treatment of denomi- nators in § 6; Theorem7.1.6is a further improvement of Theorem7.0.1using the convexity property of a growth characteristic function which is closely related to the Bost–Charles bound and behaves similarly to a Nevanlinna characteristic func- tion. In § 8, we unify our methods from §§ 6–7and obtain, with an eye to future applications, the sharpest holonomy bound in our paper. In sections §§ 9–12we return to a discussion of specific *templates* (situations in which the denominator types and singularities are fixed) in order to prepare for the application of our ho- lonomy bounds to our main irrationality results. In § 9, we use the map of modular curves *Y* (2) *→ Y₀*(2) to relate two templates over P¹∖*{*0*,*1*, ∞}* and P¹∖*{*0*,*4*, ∞}*, respectively. In § 10, we discuss some *G*-functions on P¹ ∖ *{*0*,*1*, ∞}* with simple denominator types (most of them well-known, but also one which was surprising to us), and in § 11we introduce certain local systems arising in [Zag09] which, contingent on a hypothetical linear dependence of 1, *π²*, and *L*(2*,χ−*3), give rise to more *G*-functions. § 12is concerned with proving the linear independence of all these functions over C(*x*). In §§ 13and14we give the proofs of TheoremsAandC respectively, using some explicit computations which are explained in detail in § A. (For a proof of TheoremConly, a number of subsections, including all of § 11, can

also be omitted.) Finally, the short § Bis intended as a showcase of the basic proof scheme, and can serve most particularly as an introduction to § 7.

2. The main arithmetic holonomy bound
We begin with a discussion of the dimension bounds in their simplest case.

2.1. The algebraic case. Our solution [CDT21] of the “unbounded denomina- tors” conjecture was based on the following dimension upper estimate on a certain Q(*x*)-linear space of algebraic functions. We called this type of result an *arithmetic* *holonomy bound*, and while our reason for this name remained obscure in [CDT21], we hope it should be vindicated by our present paper where we treat more general holonomic functions whose analytic continuations generate an infinite and non- solvable monodromy group. Given a holomorphic mapping *φ* : D *→* C on some neighborhood of the closed unit disc D *⊂* C and taking *φ*(0) = 0 with *|φ*
*′*

(0)*| >* 1,
we established [CDT21, Theorem 2.1] the dimension upper bound Z log + *|φ| µ*Haar dimQ(*x*)*H*(*φ*) *≤ e ·* <u>T</u> *′* (2.1.1) log *|φ* (0)*|*

on the Q(*x*)-linear span *H*(*φ*) of the ZJ*x*K formal power series *f* (*x*) whose pullback *f* (*φ*(*z*)) also converges on a neighborhood of D. Here T is the unit circle, log + *|x|* is defined to be max(0*,*log *|x|*), and *µ*Haaris just the usual Haar measure on T, so that R₁ 2*πit* the integral in the numerator can equally be written as 0 max 0*,*log *|φ*(*e*)*| dt*.

Basic Remark 2.1.2. Suppose that *f* (*x*) is a power series which extends to a holo- morphic function on a domain Ω *⊂* C containing the origin, of conformal mapping radius *ρ*(Ω*,*0) *>* 1. (See the beginning of § 2.7for a precise definition of con- formal mapping radius.) By definition, there consequently exists a biholomorphic map *φ* : D *→* Ω with *φ*(0) = 0 and *|φ* *′*

(0)*|* = *ρ*(Ω*,*0) *>* 1. In turn, the holomor-
phy of *f* (*x*) on Ω means exactly that the pulled back power series *f* (*φ*(*z*)) *∈* CJ*z*K converges on D. The bound (2.1.1) then implies that the Q(*x*)-vector space gener- ated by *f* (*x*) *∈* ZJ*x*K *and its powers* is finite dimensional (since the powers of *f* (*x*) also lie in *H*(*φ*)), and thus *f* (*x*) is algebraic (of some explicitly bounded degree). However, under these assumptions, one can already deduce the *rationality* of *f* (*x*) from the Borel–P´olya Theorem1.2.4. So the bound (2.1.1) is more interesting when *φ* is *not* univalent. (We will eventually find that the Borel–P´olya theorem too will be completely subsumed into holonomy bounds finer than (2.1.1), such as the bound (2.2.4) below, which is due to Bost and Charles [BC22], and ultimately our main new holonomy bound (2.5.4) in this paper.) A non-univalent example is as follows. Suppose that *f* (*x*) *∈* ZJ*x*K can be ana- lytically continued on any path from 0 in C avoiding both 0 and some fixed real P number *α >* 0. For example, take *f* (*x*) = (1 *−* 4*x*) *−*1*/*2 = 2 *nn* *x* *n*, and *α* = 1*/*4. Then one can take *φ* to be any holomorphic function with *φ*(0) = 0 but which has no other preimages of either 0 or *α*. One such function is

## φ(z) = αλ(z)

where *λ* is the modular *λ* function as given in (1.2.8). In this case, we have *|φ* *′*

(0)*|* =
16*α*. Hence, if *α >* 1*/*16, we deduce that *f* (*x*) is algebraic (with some degree explicitly bounded by (2.1.1) over Q(*x*)). This example is already due to Andr´e.

The paper [CDT21] is concerned with the case when *α* = 1*/*16, where there are infinitely many Q(*x*)-linearly independent algebraic examples including s *√* X *∞* 4*n* <u>1 + 1 − 16x</u> *f* (*x*) = *x* *n* =; *n*=0 2*n* 2 *−* 32*x*

but also the algebraicity fails without any additional hypothesis, as can be seen P*∞* 2 2 *n* from the hypergeometric example *f* (*x*) =*n*=0 *nn* *x*, a case used in [And96] and further discussed in [And04, Appendix A]. We refer any further discussion of the algebraic case to [CDT21]. *△*

2.2. Denominators. For linear independence proofs, as suggested by the examples in § 1, we need holonomy bounds on functions in QJ*x*K rather than ZJ*x*K. Indeed, the holonomic coefficients of interest — such as *η* = *L*(2*,χ−*3) as our primary focus here — are conjecturally transcendental, and so any realization as numbers in a period matrix must necessarily involve a local system with an infinite global mon- odromy group. On the other hand, if *P* (*x*) *∈* ZJ*x*K lies in a holonomic module *H*(*φ*) attached to some *φ* : D *→* C with *φ*(0) = 0 and *|φ*
*′*

(0)*| >* 1, then (as noted previ-
ously) it would follow that *P* (*x*) is algebraic. The *Grothendieck–Katz p-curvature* *conjecture* [Kat72,And04] (proved by Katz in many of the cases that are of geomet- ric origin) informally equates the infinitude of the global monodromy group of an integrable connection with the nonvanishing of the *p-curvature operator* — the local obstruction to integrability modulo *p* — for a positive density of the primes *p*. But we remind the reader that, even for an irreducible linear homogeneous ODE, a sin- gle Z[1*/S*]J*x*K solution does not imply vanishing of the *p*-curvatures; rather, a *basis* of Z[1*/S*]J*x¹* */h* K solutions does. As an example, the function *A*(*x*) *∈* ZJ*x*K in Ap´ery’s argument (discussed in § 1) has integral coefficients but is not algebraic. To square this example with the remarks about *P* (*x*) above, remember that the holonomy bounds are never being applied to *A*(*x*) *∈* ZJ*x*K itself, but rather to a (supposed for the contradiction!) Q-linear combination *P* (*x*) = *B*(*x*) *− ηA*(*x*) of *A*(*x*) and some other solution *B*(*x*) *∈* QJ*x*K of the same ODE. This second solution *B*(*x*) does indeed have denominators involving infinitely many primes. From [FR17], we have a conjectural P 4 understanding of the denominator types of Taylor series *P* (*x*) = *anx* *n* *∈* QJ*x*K arising from *G*-functions: there should exist *A ∈* N*>*0, *b ∈* Q*>*0, and *σ ∈* N such that

*anA* *n*+1 [1*,...,bn*] *σ* *∈* Z *∀n ∈* N; (2.2.1)

here and throughout our paper (as noted previously in the introduction), [1*,...,n*] is used to denote the lowest common multiple of the first *⌊n⌋* positive integers. The most basic example is the *G*-function log(1 *− x*). It has the type (2.2.1) with *A* = 1, *b* = 1, and *σ* = 1, but that form can in this case clearly be improved: only an *n* is needed out of the [1*,...,n*] clearance, in reflection of the fact that Z <u>dx</u> log(1 *− x*) = *x −* 1

4This is an unconditional theorem for the case of *G*-functions that “arise from geometry,” based on the existence of an *F*-crystal structure at all but the finitely many primes of bad reduction, cf. [And89, § V app.]. One can also be more precise: if *L*(*f*) = 0 for some nonzero *r*th-order Fuchsian operator having for *x* = 0 local exponents rational numbers with denominators dividing *b*, then the denominators form of *f* may be taken as *An*+1[1*,...,bn* + *b*0]*r−*1for some *A ∈* N*>*0 and *b*0*∈* Z.

is an integral of an algebraic function. It turns out, cf. § 5, that it will ultimately be important to exploit such refinements from integrals. In any case, the necessity of at least the [1*,...,bn*] denominators forces us to venture outside of the proper⁵ scope of the theory of formal-analytic arithmetic surfaces [Bos20,BC22]. With the presence of denominators, for given holomorphic *φ* : D *→* C and parameters *b ∈* Q*≥*0and *σ ∈* N, we define the *holonomic module H*(*φ*; *b*; *σ*) to be the Q(*x*)-linear span of all the formal functions of the form X *∞* <u>x</u> *n* *f* (*x*) = *an* *σ* *∈* QJ*x*K*, an∈* Z *∀n ∈* N (2.2.2) *n*=0 [1*,...,bn*]

whose *φ*-pullbacks *f* (*φ*(*z*)) converge on D. The proofs in [CDT21, § 2] extend routinely to establish a first result in this direction: Z log + *|φ| µ*Haar dimQ(*x*)*H*(*φ*; *b*; *σ*) *≤ e ·* <u>T</u> *′* *,* (2.2.3) log *|φ* (0)*|− τ*

where *τ* := *bσ* and we now assume that *φ* has the *conformal size |φ* *′*

(0)*| > e* *τ*.
Unfortunately, the holonomy bound (2.2.3), which worked nicely in the asymp- totic framework of [CDT21] where the absolute numerical coefficient was immate- rial, is now far too crude to prove the irrationality of *L*(2*,χ−*3). It is then of interest to know the least possible value that may take the place of the constant *e* in the bound (2.2.3). Progress was made by Bost and Charles [BC22, Corollary 8.3.5] who, in the original *σ* = 0 case of [CDT21], established the finer bound by ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) <u>T2</u>

*.* (2.2.4)
log *|φ′*(0)*|* In 2023, in response to our question about a similar dimension bound for the gen- eral holonomic modules *H*(*φ*; *b*; *σ*), Charles explained to us how their proof can be directly generalized to obtain ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) <u>T²</u> dimQ(*x*)*H*(*φ*; *b*; *σ*) *≤* *′*

*.* (2.2.5)
log *|φ* (0)*|− bσ*

This in particular implies (see, for example, Corollary8.1.14) that the coefficient *e* in (2.1.1) and (2.2.3) can be taken down to the better constant 2. Bost and Charles’s work has been a major stimulus for our exploration of the applications to irrationality. Inspired by [BC22], but going outside of their framework of formal- analytic arithmetic surfaces and incorporating an idea of Perelli and Zannier [PZ84], we prove in § Bthe reduction *e* ⇝ 2 in (2.2.3). In § 7, we carry this further based on some of Bost and Charles’s results from [BC22] re-interpreted for analytic pur- poses into Bost’s prior method of evaluation heights, in order to generalize (2.2.4) and (2.2.5) to incorporate a refined denominator term; see Theorem2.5.1for a special case of our bounds from § 7. Our companion treatise [CDT24] of the irra- tionality of the 2-adic zeta value *ζ₂*(5) explores these bounds in a wider context.

5A natural framework would be the construction and comparison of integrable connections over formal-analytic arithmetic varieties and their algebraizations. We do not attempt to get into such a concept in the present paper, apart from raising one specific finiteness problem in § 15.2, but we do hope to turn to it on another occasion.

2.3. A preview of the various holonomy bounds. The core of our present paper consists of refined holonomy bounds that improve (2.2.5) and unify the proof methods behind (2.2.3) and (2.2.4). One aspect of these bounds is to improve the *τ* = *bσ* term in (2.2.3); here the high-dimensional methods ultimately yield a more precise information, although the difference is invisible to all our applications in this paper. The other aspect is to carry out a more refined complex analytic estimate (see § 2.13.10and § 2.13.13for a summary of ideas) to further improve the double integral in (2.2.4); here the improvements are the same in the single variable as in the high-dimensional treatments. One technical novelty is a probabilistic input from large deviations theory which accommodates the *e* ⇝ 2 lowering in (2.1.1) even in the elementary multivariable framework of our original analysis in [CDT21, § 2]. This is established through a Diophantine approximation argument in *d* auxiliary variables, and the point of achieving the *e* ⇝ 2 coefficient improvement in precisely this way is that the high-dimensional geometric features of the *d →∞* asymptotic make an additional room for further independent improvements. The sharpest holonomy bound (Theorem8.0.1) that we have in this paper is a product of the measure concentration feature in the high-dimensional evaluation module. For the applications in this paper, including TheoremsAandC, the finest im- provement concerning the general denominators does not make a difference. We have two general simplified lines to these theorems. One is via Theorem6.0.2using the high-dimensional techniques in a basic Siegel lemma framework, but another is via Theorem7.0.1and alternatively Theorem7.1.13using single variable meth- ods. (See § 1.3for more details on the dependencies between different sections of this paper, and the various paths to TheoremsAandC.) For the application to TheoremA, Theorem7.0.1gives the weakest passable bound (sufficient by only a narrow margin) compared to these two other theorems; while its “convexity refine- ment,” Theorem7.1.10, gives a stronger bound than either of them. The proof of Theorem7.0.1is a direct combination of the work of Bost and Charles, together with our improvement of the *τ* = *bσ* term in a relatively simple setting (see Theo- rem2.5.1; this simple setting allows us to get the optimal improvement of *τ* even without a high dimensional method), and a computation in § 5to accommodate added powers of *n* in the denominator types (7.0.1). To get the stronger bounds that handle TheoremAby a more comfortable margin, we use more refined complex analytic estimates to prove Theorems6.0.2 and7.1.6. In the case of the former, the large deviations input is used not only to reach the improvement of the denominators rate term *τ*, but also to obtain a replacement of the Bost–Charles double integral by a more elementary *rearrange-* *ment integral⁶* which we introduce in § 2.4; the proofs here are fully independent of [BC22]. On the other hand, based on [BC22] and Theorem7.0.1, we undertake a closer study of the optimal archimedean estimates for the heights of the evalu- ation maps in Bost’s slopes framework, and employ these improvements to prove Theorem7.1.6. This is what we dub the *improvement from convexity*, a choice of terminology that refers to a classical theorem in the value distribution theory

|6A rearrangement integral|R|here refers to a more general set of functions than the log |φ| in||
|---|---|---|---|
|the integrand of Bost–Charles double integral. weighted combination of the functions z 7→ φ(rz), using a suitable set of radii r that facilitate our refined complex analytic estimate.|2t · (log |φ(e|)|) In general, we replace the φ inside this integrand by a piecewise|dt. The latter, as we will see in § 8.1, is larger than the|

2*πit ∗* 01

of meromorphic functions: the Nevanlinna characteristic *T* (*r,φ*) of a meromorphic function *φ* is a convex increasing function of log*r*. Further, if we choose a certain heuristically optimal Hermitian structure on the evaluation module of auxiliary polynomials, the argument of Theorem7.1.6leads to a heuristically optimal bound which we formulate as Theorem7.6.4, still using single variable methods. In the basic denominators capping such as we introduce already in Theorem2.5.1further down in this introduction, Theorem7.6.4is the same as Theorem8.0.1(cf. Re- mark8.0.6), and we expect (cf. Remark7.6.7) both to give a stronger bound than Theorem6.0.2.

We proceed now to describe some of these basic improvements, and then state a first form of our new holonomy bounds.

2.4. Variants of the Nevanlinna growth characteristic. From the starting bound (2.2.3), on further pursuing [CDT21, Remark 2.3.3], the multiple variables
R₁ + 2*πit* naturally improve Nevanlinna’s growth characteristic term 0 log *|φ*(*e*)*| dt* to R₁ 2*πit ∗* the manifestly smaller *rearrangement integral* 0 *t ·* (log *|φ*(*e*)*|*) *dt*; here and throughout our paper, we follow the classical analysis custom to designate by Z1 *g* *∗*

(*t*) := inf *{*P (*x ∈* (0*,*1) : *g*(*x*) *> s*) *≤ t}* = inf *χg−*1([*s,∞*))*dt ≤ t* *s∈*R *s∈*R 0
(2.4.1) the *increasing rearrangement* of a measurable function *g* : (0*,*1) *→* R. (See Basic Remark2.4.4.) This is the unique⁷ nondecreasing measurable function that has the same distribution function as *g*. We thus have

|Z|Z Z|
|---|---|
|1 ∗|1 1|
|0|0 0|

2*t · g* (*t*)*dt* = max(*g*(*s*)*,g*(*t*)) *dsdt,* (2.4.2)

inviting a comparison to the Bost–Charles double integral term from (2.2.4). We will see in § 8.1that the latter is always, and in practice only slightly, smaller than the former. It is, however, the left-hand side of (2.4.2) that arises naturally in the proba- bilistic character of our new argument. For our discussion here it suffices to note the trivial inequality

|Z|Z|Z|Z|
|---|---|---|---|
|1 ∗|1|1|1|
|0|0|0|0|

2*t·g* (*t*)*dt ≤* 2 max(*g* *∗*

(*t*)*,*0) *dt* = 2 max(*g*(*t*)*,*0)
*∗* *dt* = 2 max(*g*(*t*)*,*0) *dt*

(2.4.3) for any measurable function *g*, and so in particular this recovers the *e* ⇝ 2 coefficient reduction from a genuinely high-dimensional perspective following [CDT21, § 2] which is in some sense an approach “orthogonal” to the single variable analyses of either [BC22] or § 7. (These latter approaches have an Arakelovian character, and carry their own and different refinement of the Nevanlinna growth characteristic, which in § 7.1.1we dub the *Bost–Charles characteristic*.) Now the point is that the *d → ∞* argument further allows for an analogous “denominator increasing rearrangements” improvement of the term *τ* = *bσ* in the extension (2.2.3) to QJ*x*K functions. Some such improvement is essential for all our proofs of TheoremsA andC. We also do give a single variable treatment in § 7of the main results of § 6.

7Up to functions vanishing outside of a set of measure zero. Some authors prefer to use the term *nondecreasing rearrangement function*.

The high dimensional method, on the other hand, leads to an even more precise bound in the denominators aspect, a refinement that could be useful in further developments or applications of our method.

Basic Remark 2.4.4. A basic way to understand the definition of *g* *∗*

(*t*) in equa-
tion (2.4.1) is as follows. Assume that *g*(*t*) is a continuous (and hence bounded) function on [0*,*1]. If *g*(*t*) is monotonically increasing, then *g* *∗*

(*t*) = *g*(*t*). For *g*(*t*) ar-
bitrary, let *gn*(*t*) for *n ≥* 1 denote the piecewise constant step function which takes the value *g*(*k/n*) on the interval *Ik*= [(*k −* 1)*/n,k/n*) for *k* = 1*,...,n* (extending the final interval *In*to include 1). The functions *gn*(*t*) converge uniformly to *g*(*t*) as *n →∞*. Now let *gn* *∗*

(*t*) denote the step function which is also constant in the *n*
intervals *I₁*,*...*, *In*, except now taking the *n* respective values

*{g*(1*/n*)*,g*(2*/n*)*,g*(3*/n*)*,...g*(*n/n*)*}*

*rearranged* in *increasing order* (hence the name). Then *gn* *∗*

(*t*) is the increasing
rearrangement of *gn*(*t*), and the functions *gn* *∗*

(*t*) converge uniformly to *g*
*∗*

(*t*). *△*
2.5. Arithmetic holonomy bounds, basic form. Our first main result is the following simultaneous strengthening of all the *holonomy bounds* or arithmetic ra- tionality or algebraicity criteria that we have explicitly stated so far. Theorem 2.5.1. *Consider two positive integers m,r ∈* N*>*0*and an m × r rect-* *angular array of nonnegative real numbers* b := *bi,j*
1*≤i≤m,*1*≤j≤r* *, all of whose* *columns are of the form:*

0 = *b₁,j*= *···* = *buj,j< buj*+1*,j*= *···* = *bm,j*=: *bj, ∀j* = 1*,...,r,*

## for some uj∈{0,1,...,m}. Let

*σi*:= *bi,*1+*...* + *bi,r, i* = 1*,...,m*

*be the i-th row sum, and define*

X *m*X*r* <u>1 1</u>2 *τ*(b) := 2 (2*i −* 1)*σi*= *σm−* 2 *ujbj∈* [0*,σm*]*.* (2.5.2) *m* *i*=1 *m* *j*=1

*Further, consider a holomorphic mapping φ* : (D*,*0) *→* (C*,*0) *with derivative (con-* *formal size) satisfying |φ* *′*

(0)*| > e* *σ*
*m.*
*Suppose there exists an m-tuple f₁,...,fm∈* QJ*x*K *of* Q(*x*)*-linearly independent* *formal functions with denominator types of the form*

X *∞* <u>x</u> *n* *f* *i*

(*x*) = *ai,n, ai,n∈* Z*,* (2.5.3) *n*=0
[1*,...,bi,*1*· n*]*···* [1*,...,bi,r· n*]

*such that fi*(*φ*(*z*)) *∈* CJ*z*K *is the germ of a meromorphic function on |z| <* 1*, for* *all i* = 1*,...,m. Then we have the bound* ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) <u>T²</u> *m ≤* *′*

*.* (2.5.4)
log *|φ* (0)*|− τ*(b)

*If, moreover, all functions fiare* a priori *assumed to be holonomic, the condition* *|φ* *′*

(0)*| > e* *σ* *mcan be relaxed to |φ′*(0)*| > eτ*(b)*.*

With elementary methods based on the phenomenon of measure concentration in high dimensions, we prove directly in § 6the following variant using the increasing rearrangement function: ZZ Z1 log (max(*|φ*(*z*)*|,φ*(*w*)*|*) *µ*Haar(*z*)*µ*Haar(*w*) 2*t ·* (log *|φ*(*e²* *πit* )) *∗* *dt* <u>T² 0</u> *m ≤* *′* = *′* *.* log *|φ* (0)*|− τ*(b) log *|φ* (0)*|− τ*(b) (2.5.5) To highlight the similarity of *τ*(b) with the increasing rearrangement function that emerges from a simple probabilistic consideration, let us note (writing *σ₀* := 0) that the weighted average in (2.5.2) can be expressed in a form rather similar to (2.4.2):

X *m*Z*i/m*Z1X*m* !

*τ*(b) = *σi*2*tdt* = 2*t ·* (*σi− σi−*1)*χ*[0*,i/m*](*t*) *dt.* (2.5.6) *i*=1 (*i−*1)*/m* 0 *i*=1 P*m* Noting the monotonicity of the step function*i*=1(*σi−σi−*1)*χ*[0*,i/m*](*t*), our require- ment that b is column-wise nondecreasing serves as the counterpart for denomi- nators of the increasing rearrangement function (log *|φ|*) *∗*. As remarked above, we will see in § 8.1that the Bost–Charles integral in (2.5.4) can be tightly majorized R₁ 2*πit ∗* by 0 2*t ·* (log *|φ*(*e*)*|*) *dt*, with the effect that the bound (2.5.4) implies the bound (2.5.5). For either of the rearrangement integrals (2.5.5) and (2.5.6), the inte- gration weight 2*t* arises as the cumulative distribution function of ([0*,*1]*,µ*Lebesgue). One mechanism for both these improvements over (2.2.3) is held by the concentra- tion of measure phenomenon § 4; it is explained in § 6.1. For the rather rudimentary shape of the denominator type form (2.5.3) in our statement of Theorem2.5.1, a single variable proof is nevertheless also possible, as we discover with the slopes method in § 7.3. In that context, both the denominators rate term *τ*(b) and the Bost–Charles double integral term in (2.5.4) emerge from the computation of the covolume of the Euclidean lattice of auxiliary polynomial functions chosen in the usual Diophantine analysis proof scheme: the former as the minimizer of a multivariable quadratic form arising from a basic template sought for the integral structure, and the latter as the “infinite part” based on a combination (due to Bost and Charles [BC22, § 5]) of the Poincar´e–Lelong formula in complex analysis and the arithmetic Hilbert–Samuel formula in Arakelov theory.

2.6. Siegel’s *G*-functions. As discussed above, Theorem2.5.1has a crude qual- itative corollary which we may read as an arithmetic holonomicity criterion. It is due to Andr´e [And89, § VIII 1.6] (where the set of places *V* in *loc. cit.* must be assumed to be finite); in a slightly different context, the first holonomicity result of such a kind is probably the one discovered by Perelli and Zannier [PZ84, Thm. 1 B]. Corollary 2.6.1. *If a formal function f ∈* QJ*x*K *has rational coefficients of the* *form*
X *∞* <u>x</u> *n* *f* (*x*) = *an, an∈* Z (2.6.2) *n*=0
[1*,...,b₁n*]*···* [1*,...,brn*]

*and admits an analytic mapping φ* : (D*,*0) *→* (C*,*0) *with conformal size |φ* *′*

(0)*| >*
*e* *b* 1 +*...*+*br* *and such that the composite function germ f*(*φ*(*z*)) *∈* CJ*z*K *is the germ of*

*a meromorphic function on* D*, then f*(*x*) *is a* holonomic function*: there exists a* *nonzero linear differential operator L with* Q[*x*]*-coefficients that satisfies L*(*f*) = 0*.*

In this paper, we will exhibit and exploit such *f ∈* QJ*x*K whose holonomicity can be recognized by this criterion. The special form of the denominators (2.6.2) then situates us more specifically into the context of Siegel’s theory of *G*-functions; in particular, see Remark3.2.12for a discussion, the linear differential operator *L* can *a posteriori* be taken to be of the Fuchsian class with only regular singular points and with rational exponents [DGS94, III 6.1, VII 2.1, and VIII 1.5]. A major open question, which is closely related to the discussion of § 15.2with implications to irrationality proofs and effective Siegel integral points problems, is to control the possible *apparent* singularities of the linear differential operator *L* in a minimal- order *inhomogeneous* ODE *L*(*f*) *∈* Q[*x*].

Basic Remark 2.6.3. A simplest example is *f* (*x*) = log(1*− x*), with type given by (*b₁,...,br*) = (1) and minimal differential operator *L* := (1 *− x*)(*d/dx*) 2 *−* (*d/dx*), varying holonomically on the domain Ω = C ∖ *{*1*}* to define a rank-2 local system

## SpanC1,log(1 − x)

on Ω with monodromy the infinite cyclic group generated by the unipotent matrix

1 0 *T* :=*.* *−*2*πi* 1

This expresses the fact that the analytic continuation process *T* — the *local mon-* *odromy operator* — for log(1 *− x*) under the counterclockwise direction along a simple closed loop encircling the singularity *{*1*}* leaves *f₁* := 1 invariant but adds to *f₂* := log(1 *− x*) the *period −*2*πi* times *f₁*:

*T* *k* (log(1 *− x*)) = log(1 *− x*) *−* 2*πik, T* *k*

(1) = 1*.*
This holonomic example is furthermore recognized as a case of the holonomicity criterion Corollary2.6.1, for instance with the multivalent choice *φ*(*z*) := 1 *− e* *−Rz*

for any *R > e*, or the multivalent choice *φ*(*z*) := *λ*(*z*) with *|φ* *′*

(0)*|* = 16 *> e*, or the
univalent choice *φ*(*z*) := 4*z/*(1 + *z*) 2 with *|φ* *′*

(0)*|* = 4 *> e*.
In Theorem2.5.1, the denominators type is captured by the 2 *×* 1 matrix b = (0*,*1) t, with *τ*(b) = (1 *·* 0 + 3 *·* 1)*/*2 2 = 3*/*4. For the choice *φ*(*z*) := 4*z/*(1 + *z*) 2, the holonomy quotient is log 4*/*(log 4 *−* 3*/*4) *≈* 2*.*1787, an upper bound on the dimension *m* = 2 of this local system. *△*

In § 11, we will make a thorough study of Zagier’s holonomic functions [Zag09] that endow the numbers *ζ*(2) and *L*(2*,χ−*3) similarly as periods in a much more complicated local system spread over the domain Ω = C ∖ *{*0*,*1*/*9*,*1*} ∼*= H*/*Γ₀(6). For this local system, which emerged from analyzing the form of the recursion from Ap´ery’s *ζ*(2) irrationality proof [Ape79,Coh78,vdP79] and is based on the theory of Eichler integrals, we will now have the main integrality type *x* *n* */*[1*,...,n*] 2. We will then reduce the Q-linear independence problem of 1*,ζ*(2)*,L*(2*,χ−*3) to a Diophantine analysis problem on the nonexistence of a *G*-function of the type *x* *n* */*[1*,...,n*] 2 and with certain analytic properties: specifically, our task becomes to prove that Zagier’s local system cannot contain a nonzero QJ*x*K element which is regular — *overconvergent* — at the singularities *{*0*,*1*/*9*}*.

A direct application of (2.5.4), see § 2.11further down in this section, suffices for proving the irrationality of the mixed period <u>log 3</u> *L*(2*,χ−*3) *− π* <s>√</s> = *L*(2*,χ−*3) *− L*(1*,χ−*3) log 3*.* 3 3 (Another irrationality result for a mixed period is Beukers’s proof [ *√ √* Beu87, Thm 4] using modular forms that *ζ*(3)*−* 5 5 *L*(3*,χ₅*) *∈/* Q( 5).) For the irrationality proof of the pure *L*(2*,χ−*3), as discussed in § 2.3, we need an even finer result than this to also take into account the integrals of the functions. These more elaborate versions of Theorem2.5.1(including Theorems6.0.2,7.0.1,7.1.6, and7.1.13) are deferred to § 6and § 7below where they are proved. The particular application to TheoremA is fairly delicate, and among the many local systems generating *ζ*(2) and *L*(2*,χ−*3) among their holonomic coefficients, the choice that ends up working for us is highly reducible (although with nonsolvable monodromy) and involves integrations that lead to denominators essentially⁸ of the form *n*[1*,...,*2*n*] 2.

2.7. Univalent holonomy bounds and an arithmetic characterization of the logarithm. We now consider the specialization of Theorem2.5.1to the set- ting where the map *φ* is univalent. We remark that although, for general *φ*, we have various improvements of Theorem2.5.1, such as Theorems7.1.6and7.6.4 (assuming e in *loc. cit.* is 0), in the case of univalent *φ*, all these reduce to the same Theorem2.7.1below. For Ω *⊂* C a contractible domain containing 0, the Riemann mapping theorem
*≃* supplies a biholomorphic map *φ* : D *−→* Ω with *φ*(0) = 0, which by Schwarz’s lemma is uniquely defined up to pre-composing by a circle rotation. That makes the absolute value *|φ* *′*

(0)*| ∈* (0*, ∞*] well-defined; we denote it by *ρ*(Ω*,*0) and call
it *the conformal mapping radius of the pointed contractible domain* (Ω*,*0). The holomorphic mapping *φ* : D *→* C is said to be *univalent* if it is biholomorphic onto its image, or equivalently, if *φ* : D*,→* C is injective.

Theorem 2.7.1 (Univalent holonomy bound). *Under the notations and assump-* *tions of Theorem2.5.1, consider* Ω *⊂* C *a contractible domain with* 0 *∈* Ω *and* *having a conformal mapping radius ρ*(Ω*,*0) *> e* *τ*(b) *. For any m-tuple of* Q(*x*)*-* *linearly independent formal functions of the type* (2.5.3) *and meromorphic in* Ω*,* *the following holonomy bound holds:* <u>logρ(Ω,0)</u> *m ≤.* log*ρ*(Ω*,*0) *− τ*(b)

*Proof.* This follows directly from Theorem2.5.1. The point to observe is that the Bost–Charles double integral term satisfies the inequality ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) *≥* log *|φ* *′*

(0)*|,*
T² *with equality if and only if φ* : D*,→* C *is univalent on the open disc*. To see this, simply observe that the univalence is equivalent to having the bivariate holomorphic function <u>φ(z) − φ(w)</u>*′* 2 = *φ* (0) + *O* (*|z|* + *|w|*) *∈O*(D ) *z − w*

8More precisely, of the form *n*[1*,...,*2*n* + 3]2, but this can more or less be treated as having the shape *n*[1*,...,*2*n*]2, by Remark6.0.12.

to be nonvanishing throughout the unit polydisc. Hence the function <u>φ(z) − φ(w)</u>2 *G*(*z,w*) := log : D *→* R *∪{−∞}* *z − w* is plurisubharmonic, and harmonic if and only if *φ* is univalent. Both claims now follow upon remarking that *G*(0*,*0) = log *|φ* *′*

(0)*|* while
ZZ ZZ *G*(*z,w*) *µ*Haar(*z*)*µ*Haar(*w*) = log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*)*,* T² T² RR <u>1</u> by the basic integral T2 log *|z−w|* *µ*Haar(*z*)*µ*Haar(*w*) = 0. □

We note the following application of Theorem2.7.1to the logarithm function, which is the example of Basic Remark2.6.3. P*∞* *n* Theorem 2.7.2. *Suppose f*(*x*) =*n*=0*anx ∈* QJ*x*K *is a power series such that:*

*(1)* [1*,...,n*]*an∈* Z *for all n ∈* N*.*
*(2) f* (*x*) *is holomorphic on* C ∖ [1*, ∞*)*.*
*Then* *f* (*x*) = *Q₀*(*x*) + *Q₁*(*x*) log(1 *− x*) <u>1</u> *for some rational functions Q₀,Q₁ ∈* Q *x, ⊂* Q(*x*)*.* 1 *− x*

We view Theorem2.7.2as an *arithmetic characterization* of the logarithm func- tion.

*Proof.* We consider the contractible domain Ω := C ∖ [1*, ∞*), of conformal map- ping radius *ρ*(Ω*,*0) = 4 with the Riemann map *φ*(*z*)=4*z/*(1 + *z*) 2. Applying Theorem2.7.1with *m* = 3*,r* = 1, and b = (0*,*1*,*1) t with *τ*(b) = 8*/*9, the numerol- ogy <u>log 4</u> = 2*.*787050*... <* 3 (2.7.3) log 4 *−* 8*/*9 proves that there is no third such function Q(*x*)-linearly independent from the two known examples *f₁* = 1 and *f₂* = log(1 *− x*) for the type (2.6.2) with (*b₁,...,br*) =

(1) and analytic on Ω = C ∖ [1*, ∞*). This means that all such examples are of the form *Q₀*(*x*) + *Q₁*(*x*) log(1 *− x*) with *Q₀*(*x*)*,Q₁*(*x*) *∈* Q(*x*). At this point, we know that *f* (*x*) is regular (holomorphic) on C ∖ [1*, ∞*) *∩* Q, and that every point *x ̸*= 1 in C is at worst a meromorphic pole of *f* (*x*). It remains to prove two things:
h i

(i) *Q₀*(*x*) and *Q₁*(*x*) are from the subring Q *x,*
*x* <u>1</u> *,* 1*−* <u>1</u> *x* of Q(*x*). (ii)It is impossible to have *Q₀*(*x*)*,Q₁*(*x*) *∈* Q[*x,*1*/x*] without having both *Q₀*(*x*)*,Q₁*(*x*) *∈* Q[*x*]. Indeed,(ii)gives what we want assuming(i)and upon changing *f* (*x*) to (1*−x*) *k* *f* (*x*) with a sufficiently high power *k ∈* N to clear the (1 *− x*) denominators from *Q₀*(*x*) and *Q₁*(*x*). We first prove(ii). Suppose *Q₀*(*x*) and *Q₁*(*x*) are not both in Q[*x*]. If

*Q₁*(*x*) *∈* Q[*x*] *⊂* (1*/x*)Q[*x*]*,*

then *Q₁*(*x*) log(1*−x*) is holomorphic at *x* = 0, but then *Q₀*(*x*) = *f* (*x*)*−Q₁*(*x*) log(1*−*

*x*) is also holomorphic at *x* = 0 and then *Q₀*(*x*) *∈* Q[*x*]. Hence we may assume that *Q₁*(*x*) *∈* Q[*x,*1*/x*]∖Q[*x*]. After multiplying *f* (*x*) by the correct power of *x* and

a suitably divisible positive integer, we may assume that *Q₁*(*x*) *∈* Z[*x*] + Z *· x* *−*1 ∖ Z[*x*] and *Q₀*(*x*) (which is now holomorphic by the argument above) lies in Z[*x,*1*/x*] and hence also in Z[*x*], and still with the denominator property (1) in place. In turn, upon subtracting from *f* (*x*) a suitable element of Z[*x*] + log(1 *− x*)Z[*x*], we are left with analyzing the case <u>q₁ log(1 − x)</u> *f* (*x*) = *x* with *q₁ ∈* Z ∖ 0. But then the *x* *p−*1 coefficient of *f* (*x*) is equal to *q₁/p*, which, when *p > |q₁|* is a prime, is not of the required form (1). This completes the reduction step(ii). We now consider(i). Suppose for contradiction that the rational functions h i *Q₀*(*x*) and *Q₁*(*x*) are not from the subring Q *x,* *x* <u>1</u> *,* 1*−* <u>1</u> *x*; then at least one of them will

have a pole *α ∈* Q ∖ *{*0*,*1*}*. Fix a complex embedding Q*,→* C, and consider firstly the case that *α /∈* (1*, ∞*) for at least one of the poles of *Q₀*(*x*) or *Q₁*(*x*). In that case, our assumption that *f* (*x*) is holomorphic at *α* implies that

<u>V (x) −U(x)</u> *Q₀*(*x*) = *k* *, Q₁*(*x*) = *k* (*x − α*) (*x − α*)

with some *positive* integer *k ∈* N*>*0and some rational functions *U,V ∈* Q(*x*) regular and nonzero at *x* = *α*. Setting *x* = *α* in the equation

(*x − α*) *k* *f* (*x*) = *V* (*x*) *− U*(*x*) log(1 *− x*)

yields a nontrivial vanishing combination *V* <u>(α</u>)*− U*(*α*) log(1 *− α*) = 0 with nonzero *×* algebraic number coefficients *U* (*α*)*,V* (*α*) *∈* Q. But this contradicts the Hermite– Lindemann–Weierstrass theorem on transcendental values of the function log(1*− x*) on Q ∖ *{*0*,*1*}*. It remains to handle the case that *all* poles *α ̸*= 0*,*1*, ∞* of *Q₀* and *Q₁* belong to *α ∈* (1*, ∞*) *∩* Q, and that this set of poles is nonempty. Here, our *f ∈O*(C ∖ [1*, ∞*)) holomorphy condition does not rule out a meromorphic pole at *x* = *α*, and we need a different argument. As the set of poles in consideration is stable under Gal(Q*/*Q), our assumption implies that all Galois conjugates of *α* lie in (1*, ∞*) *∩* Q. We then deduce from the product formula that there is a prime *p* and a choice of a pole *α ∈* Q *∩* C*p*lying within the open disc *|x|p<* 1. Then we get the same contradiction *p*-adically, upon citing⁹ Mahler’s theorem [Mah19a] on the transcendence of all convergent values of the *p*-adic exponential function at nonzero algebraic arguments; which is equivalent to the transcendence of all values of the *p*-adic logarithm function log(1 *− x*) at the algebraic points of the punctured open unit disc 0 *< |x|p<* 1. □

Remark 2.7.4. Theorem2.7.2and its proof also holds with, for example, (1) relaxed to the form <u>1</u> 1*,...,* 1 + *n*; 100

9The *p*-adic counterpart of the full Hermite–Lindemann–Weierstrass theorem on the algebraic independence of special values of the exponential function is a well-known and still-unresolved conjecture. We refer to Nesterenko’s work [Nes08], for partial results, and [Nes19, § 2.4], for an overview of the subject and an introduction to Mahler’s argument.

but then with the weaker conclusion *Q₀,Q₁ ∈* Q[*x,*1*/x,*1*/*(1 *− x*)] from step(i) alone, where indeed 1*/x* can no longer be removed, as instanced by the func- tion *f* (*x*) = 100! *·* log(1 *− x*)*/x*. Here the constant 1 + 1*/*100 could equally be replaced by any element of (1*,*(3 log 2)*/*2) = (1*,*1*.*03972*...*). *△*

Remark 2.7.5. In the conclusion of Theorem2.7.2, we can completely characterize the possible *Qi*(*x*). Namely, *f* (*x*) = *Q₀*(*x*) + *Q₁*(*x*) log(1 *− x*) has the required form if and only if the following two conditions hold:

(1) *Q₁*(*x*) *∈* Z[*x,*1*/*(1 *− x*)].
(2) *Q₀*(*x*) lies in the Z[*x,*1*/*(1*−x*)]-module generated by *x*
*n* */*[1*,...,n*] for each *n* — equivalently, generated by *x* *q* */q* for each prime power *q*.

This gives the full description by generators and relations of the (infinite) Z[*x,*1*/*(1*−*

*x*)]-module of solutions in Theorem2.7.2. It is plain that these conditions yield the requirements of Theorem2.7.2. To prove the converse, consider an *f* (*x*) = *Q₀*(*x*)+*Q₁*(*x*) log(1*−x*) in the theorem. The conclusion for *Q₀*(*x*) is clear once we establish the conclusion for *Q₁*(*x*). Without loss of generality (after multiplying by a power of (1 *− x*)), it suffices to show that if *Qi*(*x*) *∈* Q[*x*], then *Q₁*(*x*) *∈* Z[*x*]. If *Q₁*(*x*) *∈/* Z[*x*], then there exists a prime *p* and a monomial *q₁,mx*
*m* of *Q₁*(*x*) such that the *p*-adic valuation val*p*(*q₁,m*) *<* 0 is negative and minimal amongst the *p*-adic valuations of all coefficients of *Q₁*(*x*). But now, if *p* *r* *>* deg(*Q₀*(*x*))*,*deg(*Q₁*(*x*)), it is easy to check that the *p*-adic valuation of [1*,*2*,...,n*]*an*is negative for *n* = *p* *r* + *m* and *an*the coefficient of *x* *n* in *f* (*x*). *△*

Remark 2.7.6. The resort to the Hermite–Lindemann–Weierstrass theorem and Mahler’s (partial) *p*-adic analog is not accidental in the proof of Theorem2.7.2. In fact, reversing the logic at least in part, the statement of the theorem implies, for example, the irrationality of log(1 *−* 1*/n*) for all integers *n ∈* Z ∖ *{*1*}*; for if this (archimedean) logarithm took a rational value *p/q*, then

<u>q log(1 − x) − p log(1 − x) − log(1 − 1/n)</u> *f* (*x*) := = *q ∈* QJ*x*K *∩O* (C ∖ [1*, ∞*)) 1 *− nx* 1 *− nx*

would meet the integrality and holomorphy constraints in Theorem2.7.2, but the ra- tional functions *Q₀*(*x*)*,Q₁*(*x*) *∈* Q(*x*) in the expression *f* (*x*) = *Q₀*(*x*)+*Q₁*(*x*

h) log(1 *−* i
*x*) would be singular at *x* = 1*/n*, and thus definitely not from the ring Q *x,*
1*−* <u>1</u> *x*. We shall return to this type of issue in § 15.2. *△*

2.7.7. *Theorem2.7.1as a refinement of the Borel–P´olya–Zudilin rationality cri-* *terion.* We make three remarks about Theorem2.7.1. First, in the discussion in Basic Remark2.1.2we do indeed recover the more precise rationality statement in the original Borel–P´olya theorem, for we can have *τ*(b) = *τ*(0) = 0 in that setting. Second, on a given simply connected domain Ω *∋* 0 of the complex plane with con- formal mapping radius *ρ*(Ω*,*0) *>* 1, all transcendental QJ*x*K formal function germs with a denominator type of the form
X *∞* <u>x</u> *n* *f* (*x*) = *an, an∈* Z*,* (2.7.8) *n*=0
[1*,...,b₁n*]*···* [1*,...,brn*]

## must meet a denominator type gap

*b₁* +*...* + *br≥* (2*/*3) log*ρ*(Ω*,*0)*.* (2.7.9)

If there are at least *m ≥* 2 such Q(*x*)-linearly independent functions, the coeffi- cient 2*/*3 in (2.7.9) improves to *m/*(*m* + 1). Finally, in the most basic situation of all taking Ω to be a round disc *|x| < R* of a radius *R > e* *σ* centered at 0 (as considered by Ap´ery, except that now — like Borel — we assume meromorphy rather than holomorphy), we explain how Theorem2.7.1implies that *f* (*x*) *∈* Q(*x*). Applying Theorem2.7.1directly, we deduce to start with that the corresponding Q(*x*)-vector space *H* generated by such functions is finite dimensional, and in particular consists of holonomic functions. P However, if *f* (*x*) = *anx* *n* *∈* QJ*x*K is meromorphic on Ω, then, with *ζ* = *e²* *πi/m*, so are the twists *m−* X¹ X <u>1</u>*i −ik nm*+*k* *f* (*ζ x*)*ζ* = *amn*+*kx,* *m* *i*=0 and those have the same denominator type as *f* (*x*). It follows that *H* is preserved by *x 7→ ζx* for any *m*. The (non-apparent) singularities of the corresponding dif- ferential equation cannot be invariant under all these rational rotations unless they are a subset of *{*0*, ∞}*. But this implies that any such *f* (*x*) must be meromor- phic on C, and (after clearing denominators) we may apply Theorem2.7.1again, taking now *R* to be arbitrarily large, to deduce that dimQ(*x*)*H* = 1. (Note that there do exist finite-dimensional Q(*x*)-vector spaces of dimension greater than 1 which are generated by ZJ*x*K holomorphic functions on D and are invariant un- der *x 7→ ζx* for all rational rotations; for example, the P Q(*x*)-vector space generated by 1 and *f* (*x*) = *x* *n*!. The latter, of course, is non-holonomic.) We can summarize the three remarks by the following refinement of the Borel– P´olya rationality criterion, and also of Zudilin’s determinantal criterion [Zud17].

Theorem 2.7.10. *Consider a contractible open domain* Ω *∋* 0 *in the complex plane* *and a formal power series of the arithmetic type*

X *∞* <u>x</u> *n* *f* (*x*) = *an, an∈* Z*, ∀n ∈* N*,* (2.7.11) *n*=0
[1*,...,b₁n*]*···* [1*,...,brn*]

*which is the x* = 0 *germ of a meromorphic function on* Ω*. Suppose that either*

*(i)* Ω *is a round disc |x| < R of a radius R >* exp(*b₁* +*...* + *br*)*; or else that* *(ii)the conformal mapping radius ρ*(Ω*,*0) *of* Ω *at the origin exceeds*
<u>3</u> exp (*b₁* +*...* + *br*)*.* 2

*Then f*(*x*) *∈* Q(*x*) *is the Taylor expansion of a rational function.* □

2.8. Arithmetic characterizations beyond the logarithm. In light of The- orem2.7.2, it is natural to inquire of arithmetic characterizations of other basic transcendental functions in terms of their domains of analyticity and the arithmetic behavior of their power series. In view of Bely˘ı’s theorem [BG06, § 12.3], a natural place to start is (as in Theorem2.7.2) with power series that can be analytically continued as *multivalued* holomorphic functions along all paths in P¹ ∖ *{*0*,*1*, ∞}*. Going further than the denominator type [1*,...,n*] of Theorem2.7.2requires to use a multivalent map *φ*, but there is still a local univalence input, discussed in § 2.9 and formalized in § 9.0.12and Corollary9.0.19, which is essential for our approach to irrationality proofs.

In any case, if *τ* = *τ*(b), a necessary condition for our methods to have any hope of applying is that *|φ* *′*

(0)*| > e* *τ*. A theorem of Carath´eodory [Car54, (412.8)
on page 198] shows that *|φ* *′*

(0)*|≤* 16 for all holomorphic maps *φ* : D *→* C ∖ *{*1*}*
subject to *φ* *−*1

(0) = *{*0*}*, with equality holding if and only if *φ*(*z*) = *λ*(*cz*) with
*|c|* = 1. Hence, in this setting, it is necessary that *λ* *′*

(0) = 16 *> e*
*τ* (see § 2.9for details on why the specific assumptions in Carath´eodory’s theorem is relevant). This necessary condition is certainly met by *τ* = 2. In particular, Corollary2.6.1implies that the Q(*x*)-vector space of type [1*,...,n*] 2 functions holonomic on P¹∖*{*0*,*1*, ∞}* is finite dimensional. As we shall explain below, our method of proof for both TheoremsAandCcan be summarized as making a sufficient way towards the determination of that finite-dimensional space.

Conjecture P

2.8.1. *The following conditions on a formal power series f* (*x*) =
*∞ n* *n*=0*anx ∈* QJ*x*K *convergent in |x| <* 1 *are equivalent:*

*(1) f* (*x*) *is analytically continuable as a holomorphic function to* C∖[1*, ∞*)*, and* *furthermore* as a meromorphic function *along all paths in* P¹ ∖ *{*0*,*1*, ∞};* *and there is an M ∈* N*>*0*such that* [1*,...,n*]
2 *an∈ M* *−*1 Z *for all n ∈* N*.* <u>1</u>

*(2)There are rational functions Q₀,...,Q₄ ∈* Q *x, ⊂* Q(*x*) *with*
1 *− x*

*f* (*x*) = *Q₀*(*x*) + *Q₁*(*x*) log(1 *− x*) + *Q₂*(*x*) log²(1 *− x*) + *Q₃*(*x*)Li₂(*x*) Z*x* <u>Q₄(x) log (1 − t)</u> + *√ √ dt.* 1 *− x*0*t* 1 *− t* R*x*P *∞ n* 2 Here, Li₂(*x*) := *−* 0 log(1*− t*) *d*log*t* =*n*=1*x /n* is the standard dilogarithm function branch, and the hypothetical solution space is discussed in more depth in § 10.1. One should compare this conjecture to Theorem2.7.2. In either case, one may consider a bipartite approach. The first part is to devise a setup in Theorem2.5.1that proves the finite-dimensionality of the Q(*x*)-vector space of such functions; the second part is to give a bound for this space which coincides with the number of known functions. The fact that 16 *> e* (respectively 16 *> e²*) establishes the first claim in either case. In the second case, however, the best bound on the dimension we can currently establish is 9 rather than 5 (see RemarkA.5.2 and EquationA.5.3). Ruling any possible further functions out remains a difficult problem currently beyond the reach of our methods in this paper.

Remark 2.8.2. Similarly to Remark2.7.6, the Q[*x,*1*/*(1 *− x*)] refinement con- tains, like a hidden particular clause in this form of Conjecture2.8.1, the Q-linear independence of the *x* = 1*/n* special values of the five functions 1, log(1 *− x*), 2 <u>1</u> R*x* <u>log(1−t)</u> log (1 *− x*), Li₂(*x*), and*√* 1*−x* 0 *t√*1*−t* *dt* in the statement of the conjecture, for every *n ∈* Z ∖ *{*0*,*1*}*. If for example Li₂(1*/n*) *∈* Q, then the point is that the function <u>Li₂(x) − Li₂(1/n)</u> *f* (*x*) := *∈O*(C ∖ [1*, ∞*)) *∩* QJ*x*K 1 *− nx* meets all the conditions in (1) of the conjecture, but it is manifestly not contained in the solution Q[*x,*1*/*(1 *− x*)]-module prescribed by (2). For all *|n|≥ N₀*, where *N₀* is some (large, explicitly computable) number, the Q-linear independence of the *x* = 1*/n* special values of those five functions follows as a very particular case of the general Theorem15.1.3from the theory of special values of *G*-functions. For the dilogarithm function, the first such result was proved

already by Maier [Mai27, § 8], in a work that foreshadowed (and directly inspired) Siegel’s 1929 paper [Zan14]. The irrationality Li₂(1*/n*) *∈/* Q has at present only been proved [Hat93,RV05,RV19] for *n /∈ {−*4*, −*3*, −*2*,*2*,*3*,*4*,*5*}*. The issue is discussed further in § 15.2. *△*

In the main spirit of our paper, one could even ask for variations of Conjec- ture2.8.1that allow for further (possible) singularities in the convergence disc *|x| <* 1 of the original branch *f* (*x*), for example:

Question 2.8.3. *Do the conclusions of Conjecture2.8.1still hold if the meromor-* *phic continuability on* P¹ ∖ *{*0*,*1*, ∞} in condition* (1) *is relaxed to a meromorphic* *continuability on* P¹ ∖ *{*0*,δ,*1*, ∞}, for some δ ∈* [*−*1*/*2*,*1*/*2]*?* *In particular, for a power series f*(*x*) *∈* QJ*x*K *convergent on |x| <* 1 *and defin-* *ing holonomic functions on* P¹ ∖ *{*0*,δ,*1*, ∞} of the denominators type condition* *an*[1*,...,n*] 2 *∈* Z*, where δ ∈* [*−*1*/*2*,*1*/*2] *is an arbitrary fourth puncture, does f*(*x*) *automatically extend through that fourth puncture x* = *δ to define a holonomic* *function on* P¹ ∖ *{*0*,*1*, ∞}?*

While these questions seem rather awkward for our method of rational holonomy bounds as developed in this paper, we are able to fully resolves a sub-problem intermediate in difficulty between Theorem2.7.2and Conjecture2.8.1, namely when
the denominator type has the form [1*,*2*,...,n*][1*,*2*,...,n/*2], that is “a case of
*τ* = 3*/*2” where the first new function after log(1*−x*) pops out, namely, the function log²(1*− x*). Here Conjecture2.8.1becomes the *δ* = 0 case of the following theorem,
responding affirmatively to Question2.8.3for the subcase of [1*,...,n*][1*,...,n/*2]
types: P*∞* *n*
Theorem 2.8.4. *Suppose f*(*x*) =*n*=0*anx ∈* QJ*x*K *has* [1*,...,n*][1*,...,n/*2]*an∈*
Z *for all n ∈* N*, is holomorphic in* C ∖ [1*, ∞*)*, and is analytically continuable as a* *meromorphic function along all paths in* P¹ ∖ *{*0*,δ,*1*, ∞}, for some δ ∈* (*−∞,*1)*.* *Then* *f* (*x*) = *Q₀*(*x*) + *Q₁*(*x*) log(1 *− x*) + *Q₂*(*x*) log²(1 *− x*) (2.8.5) h i *for some rational functions of the form Q₀,Q₁,Q₂ ∈* Q *x,* 1*−* <u>1</u> *x* *⊂* Q(*x*)*.* *In particular,*

*f* (*x*) *continues analytically as a meromorphic function*

(*∗*)
1 *along all paths in* P ∖ *{*0*,*1*, ∞}.*

Some immediate applications of part (*∗*) of Theorem2.8.4to Q-linear inde- pendence proofs are treated in § 2.11.12further down in this introduction, as a proof-of-concept for our method. It is there that (*∗*) is proved, as an application of Theorem2.5.1. To conclude the full Theorem2.8.4requires a subtler holonomy bound and it is carried out in § 6.8.

2.9. Overconvergence and univalent leaves. We now turn to the basic mech- anism for irrationality proofs by extending the method of Ap´ery limits. We will follow this in § 2.10with some explicit examples, and in § 2.11with a proof-of- concept application to some new Q-linear independence proofs. Consider Σ *⊂* D*R*:= *{x ∈* C : *|x| < R}* a discrete subset of the open complex disc of radius *R ∈* (0*, ∞*] (possibly including the disc center *x* = 0), and *f* (*x*) *∈* CJ*x*K a holomorphic function germ at the center point that continues analytically as a

holomorphic function along all paths in D*R*∖ Σ. Let us define the subset Σ + *f* *⊂* Σ, to necessarily include 0 if 0 *∈* Σ, to consist of those *β ∈* Σ for which the radial analytic continuation of *f* (*x*) *∈* CJ*x*K from *x* = 0 towards *x* = *β* remains bounded. We say that the power series *f* (*x*) is *overconvergent* at Σ + *f* and *extends to* D*R*∖Σ *as* *a multivalued holomorphic function*. Then the radius of convergence of the initial power series germ *f* (*x*) *∈* CJ*x*K is equal to min *β∈*(*{R}∪*Σ)∖Σ + *|β|*. The following *f* trivial lemma is crucial for our approach to TheoremsAandC; we note that this type of statement on compatibility with integrations becomes completely false if we replace *holomorphic* by *meromorphic* everywhere in the previous paragraph.

Lemma 2.9.1. *There is an equality* Σ + R*x* *f* (*t*)*dt* = Σ + *f* *.* 0 Given now a holomorphic mapping *φ* : D *→* D*R*with *φ*(0) = 0, we can apply the same notion to the pulled-back power series *f* (*φ*(*z*)) *∈* CJ*z*K, which is a *z* = 0 holomorphic function germ that extends to D ∖*φ* *−*1

(Σ) as a multivalued holomor-
phic function. In general, there is no relationship between the overconvergence sets + *−*1 + *−*1 *∗* Σ *f* *⊂* Σ *⊂* D*R*and *φ* (Σ) *φ∗f* *⊂ φ* (Σ) *⊂* D for *f* and *φ f*. But suppose there is a contractible open neighborhood 0 *∈* Ω *∈* D on which *≃* *φ|*Ω: Ω *−→ φ*(Ω) is univalent and, therefore, a conformal isomorphism onto the image open neighborhood *φ*(*U*) *∋* 0. Assume furthermore that *φ* *−*1

(0) = *{*0*}* and
that each point in *φ*(Ω)*∩* Σ + *f* has exactly one pre-image under the analytic map *φ*, that is: *φ* *−*1 *φ*(Ω) *∩* Σ + *f* *⊂* Ω*.*

Then, in particular, *f* (*φ*(*z*)) is holomorphic on at least Ω:

*−*1 + *−*1 + *−*1 + *φ* (Σ) *∩* Ω *φ∗f* = *φ* Σ *f* *∩* Ω = *φ* Σ *f* *∩ φ*(Ω)*.* (2.9.2)

This is the univalence input we alluded to. If now, in addition, *φ*(D) *∩* Σ = Σ + *f* *∩ φ*(Ω), it follows at once that the multivalued holomorphic function *f* (*φ*(*z*)) on *−*1 *−*1 + *−*1 + D ∖ *φ* (Σ) = D ∖ *φ* Σ *f* *∩ φ*(Ω) =D∖ *φ* (Σ) *∩* Ω *φ∗f* is in fact a (single- valued) holomorphic function on the whole disc D, that is a convergent power series on that disc. We summarize the basic property that we just proved:

Proposition 2.9.3. *Let f ∈* CJ*x*K *be a holomorphic function germ which extends* *as a multivalued holomorphic function on the Riemann surface* P¹ ∖ Σ*, for some* *finite set of punctures* Σ *on the Riemann sphere. Consider a disjoint partition* Σ=Σ⁰ *⊔* Σ¹*, a holomorphic map φ* : D *→* P¹ ∖ Σ¹ *that takes φ*(0) = 0*, and* *a contractible open neighborhood* 0 *∈* Ω *⊂* D *on which φ restricts as a univalent* *≃* *map (equivalently: φ|*Ω: Ω *−→ φ*(Ω) *is a conformal isomorphism). We assume that* *φ* *−*1 Σ⁰ *⊂* Ω *and that f ∈O*(*φ*(Ω)) *is holomorphic on φ*(Ω)*.* *Then, the pulled-back germ f*(*φ*(*z*)) *∈* CJ*z*K *converges on the full disc* D*.*

Remark 2.9.4. The assumptions on the triple (*φ,*Ω*,*Σ) in Proposition2.9.3can alternatively, and slightly more succinctly, be summarized by having a holomor- phic mapping *φ* : (D*,*0) *→* (C*,*0) that restricts univalently on the contractible open neighborhood Ω *∋* 0, and such that *φ* *−*1

(Σ) *⊂* Ω for the finite puncture set Σ.
We chose the formulation with Σ = Σ⁰ *⊔* Σ¹ to highlight the practical presence of universal maps *φ* when the singularity type (Σ⁰*,*Σ¹) is given but the open neigh- borhood Ω *∋* 0 is kept unspecified.

2.9.5. *The modular lambda map.* In this general context, the significance of the modular lambda map (1.2.8) is in the observation that *φ*(*z*) := *λ*(*z*) is the universal map in Proposition2.9.3for the case Σ⁰ = *{*0*}* and Σ¹ = *{*1*, ∞}* (upon keeping fluid the choice of an unspecified open neighborhood Ω *∋* 0). Its derivative *λ*
*′*

(0) = 16
therefore maximizes the conformal size of any such map. This can be considered (see Remark2.11.3for a direct connection) as the multivalent analog of the role of the domain Ω = C ∖ [1*, ∞*) and the Koebe map *φ*(*z*)=4*z/*(1 + *z*) 2 in the proof of Theorem2.7.2. Concretely, if *f* (*x*) *∈* CJ*x*K continues analytically along all paths as a holomorphic function on P¹ ∖ *{*0*,*1*, ∞}* (an example is any balanced hypergeometric series), then *f* (*λ*(*z*)) *∈* CJ*z*K converges on the open unit disc *z ∈* D. A basic illustration is the classic Jacobi formula

X *∞* 2*n* 2 <u>λ(q)</u> *n*X*∞* 2 !2

= *q* *n* *,* *n*=0 *n* 16 *n*=0 where the holonomicity in *x* = *λ*(*q*) is an expression of the Picard–Fuchs ODE for the de Rham cohomology of the Legendre elliptic curve over

*Y* (2)C= Spec C [*x,*1*/x,*1*/*(1 *− x*)]*.*

Our proof of TheoremAwill involve a similar expression § 11.1of the Picard–Fuchs ODE over the modular curve

*Y₀*(6)C*∼*= Spec C [*x,*1*/x,*1*/*(1 *− x*)*,*1*/*(1 *−* 9*x*)]*,*

in which *ζ*(2) and *L*(2*,χ−*3) emerge as the Eichler periods.

2.10. First irrationality proofs. In Remark2.8.2on Conjecture2.8.1, we ob- served that the prescribed Q[*x,*1*/*(1 *− x*)]-module has direct irrationality implica- tions on special values at points of the form *x* = 1*/n*. However, the method of our present paper only addresses Q(*x*)-vector spaces in the framework of Theo- rem2.5.1, but not their integral structures over finitely generated Q-algebras inter- mediate between Q[*x*] and Q(*x*). We now explain how even the cruder Q(*x*)-form of Conjecture2.8.1(as enhanced by Question2.8.3) casts a method for establishing irrationality proofs. These are now in the form of Ap´ery limits, as opposed to the straight special values of the functions in the relevant holonomic module. The following expands upon what we have already discussed in the introduction. The ideal situation is as follows. Given an interesting period *η*, one writes down a holonomic function *f* (*x*) with coefficients in Q(*η*). Assuming for the contradiction that *η ∈* Q and hence *f* (*x*) *∈* QJ*x*K, this function (together with its derivatives) provides a space of holonomic functions of some explicit denominator type and dimension over Q(*x*). In addition, depending on the circumstances, there will also exist other known functions in this space. Considerations of monodromy (or otherwise) typically allow one to show that this space of known functions is Q(*x*) (and even C(*x*))-linearly independent from the functions coming from *f* (*x*). If the lower bound coming from the span of such functions exceeds the upper bounds from our theorem, we obtain the desired irrationality of *η*. Consider, for instance, our task to establish the Q-linear dependence 1*,ζ*(2), and *L*(2*,χ−*3). The ideal scenario would be to use a putative Q-linear dependence to write down such an *f* (*x*) with denominators of type *τ* = [1*,*2*,...,n*]
2 which ex- tends holomorphically along all paths in P¹ ∖ *{*0*,*1*, ∞}*, but such that *f* (*x*) is *not* in the Q(*x*)-vector space generated by the five functions in Conjecture2.8.1. Then

Conjecture2.8.1would immediately give a contradiction. This is not possible, but clearly we can get away with something weaker. As mentioned, we *can* prove a bound of 9 on the dimension of such functions. Now such a bound would still be sufficient as long as the span of *f* (*x*) and its derivatives were linearly independent from these five functions and gave a complementary Q(*x*)-vector space of dimension at least 5. In practice, even this fails in two respects. First, the function *f* (*x*) we construct only generates a holonomic module of dimension 4. Second, the func- tion *f* (*x*) has additional singularities at paths in P¹ ∖ *{*0*,*1*, ∞}* to both *δ* = 1*/*9 and *δ* = *−*1*/*8. It turns out that we can still bound the space of functions by 9 with these additional singularities, but the numerology still falls *just* short of our desired application. Instead, we have to additionally also include *integrations* of these (and other) functions into our story, and this is how we ultimately achieve the proof of TheoremA, which is perhaps the most subtle of our applications. It seems useful, however, to give examples where the approach as described above works directly, first by reproving the (known by Lambert in 1761!) irrationality of log 3, and then (in Theorem2.11.17) to devising a new irrationality result.

Basic Remark 2.10.1. Turning now to the main style of applications of ho- lonomy bounds to irrationality proofs, the following is a simple example due to Zudilin [Zud17, § 3], in which case(ii), but not case(i)of Theorem2.7.10provides an irrationality proof of the period log 3 out of the consideration of the integrals Z*x* <u>1 dt</u> *f* (*x*) := *√* *√* *√* 1 *−* 4*x* + *x²*2*−* 31 *−* 4*t* + *t²* X *∞ n*(2.10.2) <u>1 x</u> = (*bn− an*log 3) *·* *n* *, an∈* Z*,* [1*,...,n*] *bn∈* Z*, ∀n ∈* N*.* 2 *n*=0 2

For the second line, we use the binomial expansion of (1 *√* *−*4*x*+*x²*) *−*1*/*2 *∈* *√* <u>ZJx/2K and</u> the fact that *−*log 2 *− x* + 1 *−* 4*x* + *x²* is an explicit primitive of 1*/* 1 *−* 4*x* + *x²*. Of course, *f* (*x*) is not a *G*-function as it has transcendental coefficients from

*√* involving log 3; rather, it is a C-linear combination of two *G*-functions on P ∖ *{*2 *±* 1

3*, ∞}*, and log 3 *∈* C gets characterized as the unique (holonomic) coefficient in such a combination to give a branch regular (holomorphic) at the smaller singularity *√* *x* = 2 *−* 3. (This is rather transparently revealed by the fact that both factors *√* in (2.10.2) switch sign after a simple loop going around that singularity *√* *x* = 2*−* 3, and thus their product has no monodromy at *x* = 2 *−* 3.) But we can turn this around and get an irrationality proof of log 3 *∈/* Q as an application of Theorem2.7.10(and, hence, ultimately of the univalent holonomy bound). Proving log 3 *∈/* Q means precisely proving that *f*(2*x*) *∈/* QJ*x*K. Suppose not. Then *f*(2*x*) *∈* QJ*x*K has, upon clearing a fixed positive integer denominator, visibly the type (2.7.11) with *r* = 1 and (*b₁,...,br*) = (1). At the same time, by construction we have *f*(2*x*) holomorphic on the domain " *√*! <u>2 + 3</u> *x ∈* Ω := C ∖*, ∞* 2

of Riemann mapping radius *√* */*
*ρ*(Ω*,*0) = 2(2 + 3) = 7*.*4641*... >* 4*.*481689*...* = *e.*

Theorem2.7.10(ii) proves that every such function *f*(2*x*) has to be a rational function. Obviously, the putative function from (2.10.2) (which would only have existed had log 3 been a rational number) is not rational, and so contrapositively this argument gives a proof of the irrationality of log 3. *√*
And yet, as 2 + 3 = 3*.*73205*... <* 5*.*43656*...* = 2*e*, the 2
*n* [1*,...,n*] denomi- nators growth rate in these approximations log 3 *√* *≈ bn/an*exceeds the reciprocal of the decay rate 2 *−* 3 of the error *|*log 3 *− bn/an|* of the approximations. In other words, case(ii)applies in the theorem, whereas case(i)does not. Thus we find an irrationality proof, by *G*-function methods, without actually constructing any rapidly convergent explicit (*holonomic*) rational approximants. (A more compli- cated construction [Sal07,Sor16] to pass the latter requirement is known in the case of log 3, but not for say log*p* where *p* is any sufficiently big prime.) As we will see, the usefulness of Theorem2.5.1lies in the possibility of using — instead of domains Ω *⊂* C as on this example — *multivalent* mappings such as *φ*(*z*) := *λ*(*z*), a holomorphic function on D whose derivative *|φ* *′*

(0)*|* = 16 *>*
*e²* fortuitously exceeds the growth rate of the [1*,...,n*] 2 layer of denominators common to several linear independence problems of interest here (including the case of TheoremsAandC), and which applies to the holonomic functions on P¹ ∖ *{*0*,*1*, ∞}*. *△*

2.11. The multivalent case: first new linear independence results. In this section, we prove half of Theorem2.8.4— namely, part (*∗*) — using a multivalent map *φ* in Theorem2.5.1, and derive as a consequence a first Q-linear independence proof which, unlike with Basic Remark2.10.1to which it is otherwise entirely sim- ilar, is actually a new result. The second half of Theorem2.8.4, which is irrelevant to this application, will be proved in § 6.8. A key point to observe is that we shall definitely need a multivalent choice for *φ*. Basic Remark 2.11.1. Koebe’s quarter theorem states that *|φ*
*′*

(0)*| ≤* 4 for all
univalent holomorphic maps of pointed domains *φ* : (D*,*0) *→* (C ∖*{*1*},*0), and that equality holds if and only if *φ*(*z*) = *G*(*cz*) with *|c|* = 1, where 2 <u>4z 1 − z</u> *G*(*z*) := 2 = 1 *−* (1 + *z*) 1 + *z*

is *Koebe’s extremal function*, the Riemann uniformization map at the origin of the slit complex plane C ∖ [1*, ∞*). In particular, if we restrict *φ* to univalent maps in Theorem2.5.1then we cannot hope to prove Theorem2.8.4since then

*|φ* *′*

(0)*|≤* 4 *<* 4*.*481689*...* = *e³*
*/*2 *.*

The Koebe map is 1 : 1 on the open unit disc but it extends to a 2 : 1 rational map C ∖ *{±*1*}→* C ∖ *{*1*}*. Pre-composing this quadratic rational map with the Riemann uniformization map p D *→* C ∖ ((*−∞, −*1] *∪* [1*, ∞*)), which is simply the map *G*(*z²*) = 2*z/*(1 + *z²*), we end up with the bivalent map

p <u>8(z + z³) 1 − z</u>4 *φ* : D *→* C ∖ *{*1*}, φ*(*z*) := *G G*(*z²*) = 4 = 1 *−.* (1 + *z*) 1 + *z* (2.11.2) In the present section, analogously to the role of Koebe’s univalent map for the proof of Theorem2.7.2, we make a use of the basic properties of the bivalent map (2.11.2). *≃* This map bijects (*−*1*,*1) *−→* (*−∞,*1) and is bivalent on D ∖ (*−*1*,*1), taking either

of the two connected halves conformally isomorphically onto C ∖ (*−∞,*1]. This shows in particular that the case *φ* : (D*,*0) *→* (C ∖ *{*1*},*0) in Proposition2.9.3 with Σ¹ = *{*1*, ∞}* and an *arbitrary* Σ⁰ *⊂* (*−∞,*1) can have a derivative as big as *|φ* *′*

(0)*|* = 8. *△* The continuation of this construction explains the central role of the modular
lambda map in our paper:

Remark 2.11.3. We can repeat the process of getting from *G*(*z*) = 4*z/*(1 + *z*) 2 p 3 4 to *G G*(*z²*) = 8(*z* + *z*)*/*(1 + *z*) by post-composing next with the Riemann map of the complement in C of the union of the four normal external rays out from the fourth roots of unity *z* = *±i* (the points that give additional zeros of the map (2.11.2), that we want to avoid having for Σ⁰ = *{*0*}*) and *z* = *±*1 (which give values 1 and *∞* for (2.11.2), which we want to avoid having for Σ¹ = *{*1*, ∞}* p <u>). But</u> the Riemann map of this Z*/*4-rotationally symmetrically slit region is just 4 *G*(*z⁴*). The result is the quadrivalent map r! *√* 2 2 *√* 4 p <u>8 2 1 + z 1 + z</u> *φ* : D *→* C ∖ *{*1*}, φ*(*z*) := *G G G*(*z⁴*) = *√ √* 4 *,* *z* 2 + 1 + *z⁴*

*′* *√* (2.11.4) which has the bigger derivative *φ* (0) = 8 2 while still serving in Proposition2.9.3 for the case Σ⁰ = *{*0*}* and Σ¹ = *{*1*, ∞}*. Continuing these iterations, we find that the nesting with *n* square roots v u r! u p *n* *φn*: D *→* C ∖ *{*1*}, φn*(*z*) := *G*t*G G ··· G*(*z²*)  (2.11.5)

continues to serve in the Σ⁰ = *{*0*},* Σ¹ = *{*1*, ∞}* case of (2.9.3), while having the derivative *′n* 1+<u>1</u>+<u>1</u>+*...*+<u>1</u><s>n</s> 1*−*2 *−n−*1 *φ* (0) = 42 4 2= 16*.* (2.11.6) This constructs a sequence of 2-solvable algebraic power series *φ₀*(*q*)*,φ₁*(*q*)*,φ₂*(*q*)*,...* in CJ*q*K starting with the Koebe map *φ₀*(*q*) = 4*q/*(1+*q*) 2 and converging coefficients- wise, as well as locally uniformly on *q ∈* D, to the modular lambda map (1.2.8). The latter fact was known in essence to Landen, Legendre, and Gauss [BB98, § 1] <u>a+b</u> *√* in the form of the *arithmetic-geometric mean iteration* (*a,b*) ⇝ 2 *, ab*. *△*

We base our proof of Theorem2.8.4on the bivalent example p 3 4 *φ*(*z*) := *G G*(*z²*) = 8(*z* + *z*)*/*(1 + *z*)

from Basic Remark2.11.1. Crucially, the restriction to D of this rational map has *′ ≃* the fairly big derivative *φ* (0) = 8 all the while inducing a bijection (*−*1*,*1) *−→* *≃* (*−∞,*1) and conformal isomorphisms D *∩{*im(*z*) *>* 0*} −→* C∖(*−∞,*1] and D *∩* *≃* *{*im(*z*) *<* 0*} −→* C∖(*−∞,*1]. The rationality of this basic function also allows for an explicit formula of the double integral occurring in the holonomy bound (2.5.4).

Lemma 2.11.7. *The Bost–Charles double integral of the map*

*φ*(*z*) := 8(*z* + *z³*)*/*(1 + *z*)

*has the following explicit evaluation:* ZZ <u>4G</u> log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) = log 8 +*,* (2.11.8) T2 *π* *where G* := *L*(2*,χ−*4) *is the Catalan constant.*

*Proof.* This time, to compare with the proof of the univalent case of Theorem2.7.1, we have the factorization <u>φ(z) − φ(w) (1 − zw)(1 + ix − iy − xy)(1 − ix + iy − xy)</u> = 8 4 4 *,* (2.11.9) *z − w* (1 + *z*) (1 + *w*)

which does have zeros on the unit polydisc D²: the Bost–Charles *overflow* [BC22, § 5] is positive, and it equals the Mahler measure

*m* 1 + *x²* + *y² −* 4*xy* + *x²y²* = *m*(1 + *ix − iy − xy*) + *m*(1 *− ix* + *iy − xy*)

= 2*m*(1 + *x* + *y − xy*) = 4*G/π,*

where the two integrals make the respective unimodular change of variables (*x,y*) ⇝ (*±ix, ∓iy*), and the last evaluation is due to Smyth [Boy98]. □

We will divide the proof of Theorem2.8.4into two parts: property (*∗*) in our statement of the theorem, regarding the meromorphic extendability through *δ* in all analytic continuations; and the derivation of the full form (2.8.5) granting (*∗*). We now prove the first part — property (*∗*) — and derive from it a showcase application in § 2.11.12to Q-linear independence. The second part is subtler and will be proved in § 6.8based on the refined holonomy bound Theorem6.0.2.

*Proof of part* (*∗*) *in Theorem2.8.4.* Suppose to the contrary that there exists a *δ ∈* (*−∞,*1) ∖ *{*0*}* such that *f* (*x*) converges on *|x| <* 1 while having analytic continuations along all paths in P¹ ∖ *{*0*,δ,*1*, ∞}* and with eventually a nontrivial local monodromy around *x* = *δ*. Consider the M¨obius involution *x 7→ x/*(*x −* 1)
that fixes the origin of the expansions, preserves the [1*,...,n*][1*,...,n/*2] denom-
inators type, exchanges the punctures 1 *↔ ∞*, and maps *δ ↔ δ/*(*δ −* 1) to a different puncture (since *δ ̸*= 2), which is also in (*−∞,*1). Then the formal power series *f x/*(*x −* 1) *∈* QJ*x*K has similar properties to *f* (*x*), except now for having meromorphic continuations along all paths in P¹ ∖ 0*,δ/*(*δ −* 1)*,*1*, ∞* and with eventually a nontrivial local monodromy around *x* = *δ/*(*δ −* 1). As *δ ̸*= *δ/*(*δ −* 1),
it follows at once that the following five functions, all of the [1*,...,n*][1*,...,n/*2]
denominator type, are C(*x*)-linearly independent:

2<u>x</u> 1*,* log(1 *− x*)*,* log (1 *− x*)*, f* (*x*)*, f.* (2.11.10) *x −* 1 We use Theorem2.5.1with the 5 *×* 2 array t 0 1 1 1 1 b :=1 1 1*,* 0 0 2 2 2 corresponding to the denominator types in the ordered list (2.11.10). We calculate <u>1 · 0 + 3 · 1 + (5 + 7 + 9) · (3/2) 69</u> *τ*(b) = 2 = = 1*.*38*.* (2.11.11) 5 50 For the map *φ*, we select <u>8(z + z³)</u>2 3 4 *φ*(*z*) := 4 = 8*z −* 32*z* + 88*z −* 192*z* +*...,* (1 + *z*)

whose basic implications we discussed in Basic Remark2.11.1. This map meets the criteria in Proposition2.9.3for Σ¹ := *{*1*, ∞}* and Σ⁰ := *{*0*,δ,δ/*(*δ −* 1)*}⊂* (*−∞,*1), and with *f* (*x*) replaced by *Q*(*x*)*f* (*x*) for a suitable non-zero polynomial *Q ∈* C[*x*] ∖ *{*0*}* such that *Q*(*x*)*f* (*x*) and *Q*(*x*)*f* (*x/*(*x −*1)) are *holomorphic* (rather than merely meromorphic) under analytic continuation along the *φ∗*-images of all paths in D ∖ *{*0*}*. For the Q(*x*)-linear span *H* of the five functions (2.11.10), Proposition2.9.3 thus gives *φ* *∗* *H⊂M*(D), supplying the analyticity hypotheses for Theorem2.5.1. By Lemma2.11.7, the holonomy bound (2.5.4) becomes

<u>log 8 + (4G/π)</u> 5 = *m ≤* = 4*.*640395*...,* log 8 *−* 69*/*50 a contradiction. □

2.11.12. *Some mixed periods.* We give an application to irrationality of the theorem we just proved. Lemma 2.11.13. *Define*
1 *HA*(*x*) := *√ ∈* ZJ*x*K*,* 1 *−* 4*x* Z*x* 1 <u>1 1</u> *HB*(*x*) := *√ √ dt ∈* QJ*x*K*,* 1 *−* 4*x*01 *− t* 1 *−* 4*t* Z*x* 1 <u>log(1 − t)</u> *HC*(*x*) := *√ √ dt ∈* QJ*x*K*,* 1 *−* 4*x*0*t* 1 *−* 4*t* Z*x* 1 <u>log(1 − t) 1</u> *HD*(*x*) := *√ √ dt ∈* QJ*x*K*.* 1 *−* 4*x*01 *− t* 1 *−* 4*t* *Then HA*(*x*)*, HB*(*x*)*, HC*(*x*)*, and HD*(*x*) *have |x| <* 1*/*4 *for the convergence* *disc of their Taylor series, and continue as holomorphic functions along all paths* *in* P¹ ∖ *{*0*,*1*/*4*,*1*, ∞}. They have the respective denominator types* 1*, for HA;*
[1*,*2*,...,n*]*, for HB and* [1*,*2*,...,n*][1*,*2*,...,n/*2]*, for HC and HD. A simple coun-*
*terclockwise loop encircling the singularity x* = 1*/*4 *induces the following unipotent* *local monodromy operator:* *T* (*HA*) = *− HA* = *HA −* 2*HA,*

*T* (*HB*) = *HB −* 2*L*(1*,χ−*3)*HA,*

<u>π²</u> (2.11.14) *T* (*HC*) = *HC* + *HA,* 9 *T* (*HD*) = *HD −* 2 (*L*(1*,χ−*3) log 3 *− L*(2*,χ−*3)) *HA.*

*We also have* <u>π</u> *L*(1*,χ−*3) = <s>√</s>*.* (2.11.15) 3 3

*Proof.* All are straightforward; we indicate the computation of the *x* = 1*/*4 local monodromy operator *T*. The first equation, *T* (*HA*) = *−HA*, is evident as the ana- lytic continuation must be the unique algebraic conjugate. The equation for *T* (*HB*) follows from (2.11.15) and the closed form integration evaluation (and integration *√* by parts using arctan(1*/* 3) = *π/*6) q arctan <u>1−4x</u> <u>π 2 3</u> *HB*(*x*) = <s>√</s> *HA*(*x*) *−* <s>√</s> *√,* (2.11.16) 1 *−* 4*x*

where the second term is regular at *x* = 1*/*4. In general, just like in Basic Re- mark2.10.1, for any meromorphic function *f* (*x*) around *x* = 1*/*4 we have the <u>1</u> R*x* <u>f (t)</u> meromorphy of*√* 1*−*4*x* 1*/*4 *√* 1*−*4*t* *dt* near *x* = 1*/*4 (with both factors switching signs under the monodromy operator *T*). Consequently, the *x* = 1*/*4 monodromy operator *T* acts by

*T* (*HA*) = *−HA* = *HA −* 2*HA,* Z1*/*4 <u>1 1</u> *T* (*HB*) = *HB −* 2*HA √ dt,* 01 *− t* 1 *−* 4*t* Z1*/*4 <u>log(1 − t)</u> *T* (*HC*) = *HC −* 2*HA √ dt,* 0*t* 1 *−* 4*t* Z1*/*4 <u>log(1 − t) 1</u> *T* (*HD*) = *HD −* 2*HA √ dt.* 01 *− t* 1 *−* 4*t* Fairly straightforward integrations reveal the holonomic coefficients Z1*/*4 <u>1 1</u> *π* *√ dt* = *√* = *L*(1*,χ−*3)*,* 01 *− t* 1 *−* 4*t* 3 3 reaffirming (2.11.16), and Z1*/*4 2 <u>log(1 − t) π</u> *√ dt* = *−.* 0*t* 1 *−* 4*t* 18 Lastly, an only slightly more involved integration — or a computing package — leads to the evaluation of Z <u>log(1 − x)</u> 1 *V* (*x*) := *√ dx* 1 *− x* 1 *−* 4*x* as     r r 2*i*  1 *−* 4*x*  1 *−* 4*x*  4(1 *− x*)  *− √* arctan arctan *− i* log q 2 3 3 3<u>1−4x</u> 1 + 3   q  <u>4x−1</u> *−* 1 <u>2i</u> Li  q <u>3</u>  + <s>√</s>2*,* 3 <u>4x−1</u> + 1 3

whereupon the familiar formulas <u>1 π</u> arctan <s>√</s> =*,* 3 6 <u>π</u> *L*(1*,χ−*3) = <s>√</s>*,* 3 3 <u>π²</u> Li₂(*−*1) = *−,* 12 *√* 2*πi/*3<u>π² 3</u> Li₂ *e* = *−* + *i L*(2*,χ−*3) 18 2 straightforwardly evaluate the requisite holonomic coefficient Z1*/*4 <u>log(1 − t)</u> 1 *√ dt* = *V* (1*/*4) *− V* (0) = *L*(1*,χ−*3) log 3 *− L*(2*,χ−*3)*.* 1 *− t* 1 *−* 4*t*

The lemma follows from these integral evaluations. The special value (2.11.15), which we used in the preceding derivation, is none other than the Dirichlet class *√* number formula for the complex quadratic field Q( *−*3). □

From part (*∗*) that we already proved in Theorem2.8.4(assuming Theorem2.5.1, whose treatment is in § 7), we can thus readily derive a Q-linear independence result out of the circumstance that the *x* = 1*/*4 local monodromy operator *T* simultaneously transforms *HA,HB,HC*, and *HD* by a scalar multiple of the common function *HA*. The linear independence thus sifting through is for the holonomic coefficients in these monodromies:

Theorem 2.11.17. *The four periods* <u>π</u>2<u>π</u> 1*,* <s>√</s>*, π,* 3*L*(2*,χ−*3) *−* <s>√</s> log 3 3 3 *are* Q*-linearly independent.* *In particular, the Mahler measure* 4 Z1Z1 2*πis* 2*πit* 4 <u>(1 + x + y) (1 + e + e)</u> *m* = log *dsdt /∈* Q (2.11.18) 30 03 *is irrational.*

## Proof. By Lemma2.11.13, a C-linear combination

*f* (*x*) = *aHA*(*x*) + *bHB*(*x*) + *cHC*(*x*) + *dHD*(*x*) (2.11.19)

overconverges at the singularity *x* = 1*/*4 if and only if

*π π² π* *a* + *b √ − c* + *d √* log 3 *− L*(2*,χ−*3) = 0*.* 3 3 18 3 3 If this relation held with some nonzero integer vector (*a,b,c,d*) *∈* Z⁴∖ *{*(0*,*0*,*0*,*0)*}*, the combination (2.11.19) would have had all the requirements of Theorem2.8.4 with *δ* := 1*/*4. Yet, clearly, *f* (*x*) does not vary holonomically on P¹ ∖ *{*0*,*1*, ∞}*, only on P¹ ∖ *{*0*,δ,*1*, ∞}* = P¹ ∖ *{*0*,*1*/*4*,*1*, ∞}*. The irrationality of the Mahler measure (2.11.18) follows immediately by Smyth’s formula (1.1.2), which we can rewrite as

<u>(1 + x + y)</u> 4 *m* = 4*m*(1 + *x* + *y*) *−* log 3 3 *√* <s>√</s> <u>π</u> <u>3 3 3L(2,χ</u>*−*2<u>) −3log 3</u> = *L*(2*,χ−*3) *−* log 3 = *√.* *π π* 3

This concludes the proof assuming Theorem2.5.1, which we already proved to imply the requisite part (*∗*) of Theorem2.8.4. Theorem2.5.1will be proved in § 7, and the full Theorem2.8.4(which we did not need in the preceding argument) will be completed in § 6.8. □

2.12. How we prove holonomy bounds. We distinguish three principal steps:
(i)Setting up an auxiliary polynomials module
P ( *Q₁,...,Qm*), by which we *m* consider auxiliary functions such as *F* :=*i*=1*Qifi*or its multivariable generalizations. (ii)Arranging a Dirichlet box principle or Thue–Siegel lemma for the unknown coefficients of the auxiliary polynomials *Qi*to have the associated func- tion *F* vanish to a high order at *x* = 0.

(iii)Performing a Diophantine analysis of the lowest order coefficient of the auxiliary function *F*. In especially favorable circumstances such as Hermite’s approximants to the expo- nential function [Her1874,Her1893] or the ensuing approximants to the logarithm and binomial functions [Chu79,Chu83b], step(ii)is replaced by an explicit con- struction of the requisite polynomials *Qi*. Some simplest examples are discussed in § 3.3. Such constructions, in the rare occasions that they are possible, usually lead to stronger quantitative results than(ii). For our intricate applications, how- ever, as well as for the abstract theorems, some form of the Dirichlet box principle is essential. The simplest arrangement, which already obtains *some* (rather poor) holonomy bound on the maximal number *m* of Q(*x*)-linearly independent functions, is the following. A commonly used corollary of Siegel’s lemma [BG06, Lemma 2.9.1] states that for a linear homogeneous system of *M* linear equations in which the coefficients are rational integers of absolute values bounded exponentially in a parameter *α*, while the number *N* of free variables is no less than twice the number of equations to be solved (*N ≥* 2*M*), there exist solutions whose components are rational integers, not all zero, and with absolute values bounded exponentially in max (*α,* log*N*). (Cramer’s formula constructs explicitly a nonzero solution of the linear system as soon as the number of free variables strictly exceeds the number of equations; but the determinantal expression of this solution gives in general a bound which is exponential in *Mα* rather than *α*; in our setting with *M ≍ α*, this means that the Cramer solution is bounded exponentially in *α²* rather than *α*. For Hermite–Pad´e approximants to holonomic functions this is not a methodological limitation but actually the correct size in a majority of naturally occurring cases; cf. [BC97b] for a complete study of the algebraic case.) Following Thue [Thu77, § 11], we can improve the upper bound on the solution of the linear system, from exponential in *α* to asymptotically subexponential in *α*, by using *N* = (1 + *C*)*M* free variables for a large constant *C*. Siegel’s lemma then supplies nontrivial solutions in rational integers bounded in magnitude by exp *O* (*α/C*); this becomes subexponential in the asymptotic where *C → ∞* after *α →∞*. Hence, if we have a Q(*x*)-linearly independent set *f₁,...,fm*with denominators of the type *A* *n*+1 [1*,...,bn*] *σ* and with *m* sufficiently big with regard to *A,b,σ*, and the smallest convergence radius of an *fi*(*x*) (this is ultimately handled in Lemma6.2.6, in a high-dimensional setting that we will need for proving our refined bounds), Siegel’s lemma guarantees the existence of a *nonzero* auxiliary function X *m* *F* (*x*) := *Qi*(*x*)*fi*(*x*) = *βx* *n* + *O*(*x* *n*+1 ) *∈* QJ*x*K*, β ∈* Q *×*

*i*=1 that vanishes to some high order *n* at *x* = 0, all the while involving integer poly- nomials *Qi∈* Z[*x*] whose degrees and coefficients, taken on the logarithmic scale, 10

are smaller than an arbitrary desired linear rate *cn* in the vanishing order *n*. But the meaning of “an arbitrary desired linear rate *cn*” is that an arbitrarily small *c >* 0 is attainable when the number *m* of independent functions *fi*(*x*) is supposed correspondingly large: giving a combined number of as many as *N* =

10This means that all these polynomials have degrees smaller than *cn* and rational integer coefficients with absolute values *≪ ecn*.

*mD* undetermined coefficients for the auxiliary polynomial *m*-tuple (*Q₁,...,Qm*) *∈* Z[*x*] *⊕* deg *m<D*. Making this quantitative will ultimately read into holonomy bounds such as (2.5.4). To explain where those derive from, observe that if the functions *f* *i*

(*x*) are of the denominator type [1*,...,b₁n*]*···* [1*,...,brn*], then since the auxiliary
*Qi*(*x*) have integer coefficients, the lowest order coefficient *β ∈* Q *×* is some *nonzero* rational number of this denominator, hence <u>1</u> *|β|≥.* (2.12.1)
[1*,...,b₁n*]*···* [1*,...,brn*]
By the prime number theorem, this gives a Diophantine lower bound by

*e* *−*(*b*1 +*...*+*br*)*n*+*o*(*n*)

<u>on</u> that leading coefficient. Now suppose we have a holomorphic mapping *φ* : (D*,*0) *→* (C*,*0) of derivative *|φ* *′*

(0)*| > e* *b* 1 +*...*+*br*
and turning all *fi*(*φ*(*z*)) *∈* CJ*z*K holomorphic (*convergent*) in a neighborhood of the closed unit disc *z ∈* D. Then *G*(*z*) := *z* *−n* *F* (*φ*(*z*)) = *φ* *′*

(0) *n* *β* + *O*(*z*) is a holomorphic function in a neighborhood
of the closed unit disc, but taking an exponentially large value

X*r* !!

*|G*(0)*|* = *|φ* *′*

(0)*|* *n* *|β|≥* exp log *|φ*
*′*

(0)*|− bhn* + *o*(*n*) (2.12.2) *h*=1
at the center *z* = 0 of that disc. Yet, since by construction the degrees of the polynomials *Qi*(*x*) are smaller than *cn* while their coefficients are smaller than *e* *cn*, we know in this construction that on the unit circle T the holomorphic function *G*(*z*) has the pointwise upper bound

sup *|G|≤* exp *O c* max log *|φ| · n.* (2.12.3) T T Since we can make the coefficient *c >* 0 arbitrarily small upon assuming *m* to be correspondingly big, but the maximum principle for holomorphic functions restrains the left-hand side of (2.12.2) to be not greater than the left-hand side of (2.12.3), our assumption of the positive rate in the lower bound (2.12.2) sets an upper limi- tation on the maximal number *m* of our Q(*x*)-linearly independent functions *fi*(*x*). This dimension bound only depends on the holomorphic mapping P *φ* and on the *′ r* positive difference log *|φ* (0)*|−h*=1*bh*that occurred through (2.12.2). We call it an *arithmetic holonomy bound* due to the Diophantine way it was proved. For simplicity of this sketch, we assumed the *fi*(*φ*(*z*)) to be holomorphic rather than meromorphic functions on a neighborhood of the closed unit disc. The general meromorphic case is handled in exactly the same way just by changing the definition of the holomorphic function *G*(*z*) to *G*(*z*) := *h*(*z*)*z* *−n* *F* (*φ*(*z*)), where *h ∈O*(D) is a holomorphic function on a neighborhood of the closed unit disc that has *h*(0) = 1 and all *h*(*z*)*fi*(*φ*(*z*)) simultaneously holomorphic on that disc. In particular, this sketch proves Andr´e’s holonomicity criterion (Corollary2.6.1), for by the chain rule, the Q(*x*)-linear span of all *f* (*x*) in Corollary2.6.1is closed under the derivation *d/dx*. This is how holonomy arises out of finiteness theorems.

2.13. Refined methods. This subsection is a deeper and more technical intro- duction than the rest of § 2, and it serves as a more detailed summary of the ideas in the proofs of our holonomy bounds. It is not strictly required for the logic of these proofs. The reader might therefore opt to skip any part in the following, and refer back as needed later.

The rudimentary proof method we just described in § 2.12is completely stan- dard in the subject of Diophantine analysis. It is referred to as Gelfond’s method in the works of D`ebes [D`eb86] and Andr´e [And89, § VIII.3], and found its first applications to arithmetic algebraization in the trailblazing work [CC85b,CC85c] of David and Gregory Chudnovsky. Our AppendixBrefines these ideas through the prism of Perelli and Zannier’s work [PZ84] to re-derive the bound (2.2.3) in our context, including the *e* ⇝ 2 coefficient reduction by a single-variable analysis. As mentioned in § 2.3, for our applications to irrationality, we have two alternative lines of holonomy bounds: one via high-dimensional techniques (Theorem6.0.2, which implies (2.5.5)), and the other via the single variable slopes method (Theo- rem7.0.1, which implies Theorem2.5.1, and its strengthening Theorem7.1.6). We now discuss what can be improved in the preceding scheme to obtain these two lines of refined results separately. We begin with the ideas of the proof of Theo- rem6.0.2, based on Diophantine approximation in several variables. The basic idea can be summarized by saying that our multivariable evaluation module will lose none of the simplicity of the essentially one-dimensional features similar to § B, yet it also has all the added flexibility of the Law of Large Numbers inherent in any Diophantine approximation scheme with *d →∞* variables.

2.13.1. *The possible vanishing orders.* We can formulate step(i)of the preceding scheme differently. We do this just as easily in a multivariable framework with x := (*x₁,...,xd*), which as we will see is ultimately advantageous for the proofs upon working with the *d*-th Cartesian power of the single-variable evaluation module. Given
- ** a Q(x)-linearly independent set *{f*i(x)*}*i*∈I*of QJxK formal power series, to be indexed by a finite set *I* which for our purposes will be taken a subset *I ⊂{*1*,...,m}*
*d*,

- ** and a bounded Lebesgue-measurable subset Ω *⊂* [0*, ∞*)
*d*, we can express the preceding argument by introducing a parameter *D* and taking (*Q₁,...,Qm*), or (*Q*i)i*∈I*in this generality, to range from the *auxiliary polynomials* *module* *I* k *d ⊕I* *ED,*Ω:= SpanZx : k *∈* (*D ·* Ω) *∩* Z*,*

a free Z-module of rank *RD,* *I* Ω= (1 + *o*(1))(#*I*) vol(Ω)*D* *d*. For the original case of *d* = 1, *I* = *{*1*,...,m}*, and Ω = [0*,*1), we simplify the notation to *ED* = Z[*x*] *⊕* *<D* *m*, *{*1*,...,m}* of rank *RD,* [0*,*1) = *mD*. The Q(x)-linear independence condition on the *f*i(x) means exactly that, for all *D* and Ω, the *evaluation homomorphism* X *ψD*: *ED,* *I* Ω*,→* QJxK*,* (*Q*i)i*∈I7→ Q*i*f*i*∈* QJxK*,* i*∈I* is injective. (We drop Ω and *I* from the notation of *ψD*, as they will ultimately be considered fixed throughout the procedure, whereas *D* will be the first asymptotic parameter to be let *→∞*.) In the outline § 2.12, we considered some power series *F* (*x*) = *βx* *n* + *O*(*x* *n*+1 ) from the range of this evaluation map (for *d* = 1) that vanished at *x* = 0 to the exact P order *n*. But the possible leading order exponents n *∈* N *d* in any *F* =i*Q*i*f*i*∈* *ED,* *I* Ωtake up exactly *RD,* *I* Ω= dimQ(*ED,* *I* Ω*⊗*Q) possibilities that depend only on the evaluation module (*ED,ψD*), and not on the specific element (*Q*i) *∈ ED,* *I* Ω. These

*(vanishing) filtration jumps¹¹* form a size-*RD,* *I* Ωsubset of N *d*, which we formally define in § 3.1.3. For our final results in this paper, we ultimately only consider single variable ODEs. The high-dimensional modules *ED,* *I* Ωarise from involving the *d*-fold Carte- sian power

*d*Y *d* *{*1*,...,m} d* *ED,* [0*,*1)*d* = *ED ×···× ED, f*i(x) := *fis*(*xs*)*,* of rank (*mD*)*,* (2.13.2) *s*=1 *{*1*,...,m}* of the univariate module *ED* = *ED,* [0*,*1) generated by the functions *f₁,...,fm∈* QJ*x*K of Theorem2.5.1, and their suitable submodules — this is the idea of measure concentration in the *d →∞* limit — given by restriction to statistically preponder- ant subsets Ω *⊂* [0*,*1) *d* and *I ⊂{*1*,...,m}* *d*. A basic idea for our new developments here over the results in [CDT21, § 2] is a simple lemma (Corollary3.1.11) about the commutation in the formations of Cartesian products of evaluation modules and the sets of vanishing filtration jumps. Concretely, the (*mD*) *d* filtration jumps of the evaluation module (2.13.2) are at a Cartesian power set of the form *S* *d* for some *S ⊂* N with #*S* = *mD*.

2.13.3. *Methods from differential algebra and functional bad approximability.* In our proofs of the general holonomy bounds, we use a more precise information on the vanishing filtration jumps. This takes on the role of the “zero estimates” in the traditional transcendence theory proofs. In our context, the latter can be seen as functional analogs of the Schmidt Subspace theorem on bad approximability. (See, indeed, [Wan04] for the case of algebraic functions.) Easier but cruder versions — analogous rather to Liouville’s Diophantine inequality for differential algebra — in- clude the prototypical Shidlovsky lemma [Shi89, § 3.5, Lemma 8] from the historical proof [Shi59] of the Siegel–Shidlovsky theorem on special values of *E*-functions, with its multitude of effectively computable variations [Chu80, § 11], [BB85,BCY04], [Ber12, § 2] available in the literature. The general bad approximability theorem was known as Kolchin’s problem ([Kol59], see Problem3.2.7), before it was proven independently by David and Gregory Chudnovsky [CC83] and Osgood [Osg85], for the essential case of holonomic *f₁,...,fm*. Its statement amounts to saying that the vanishing filtration jumps set *S* is close to the generic jumps *{*0*,*1*,...,mD −*1*}*, in the sense that
*S ⊂* 0*,*1*,...,mD* + *of*1*,...,fm*(*D*)*,* #*S* = *mD.*

In an asymptotic sense, this almost determines the vanishing filtration jumps for all the holonomic evaluation modules of relevance to our paper: those being the modules *ED,* *I* Ωwith Ω *⊂* [0*,*1) *d* of vol(Ω) = 1*−od→∞*(1); *I ⊂{*1*,...,m}* *d* with #*I* = *m* *d* *− od→∞*(*m* *d* ), and holonomic *f₁,...,fm*. These improvements are discussed in § 3.2. Technically, for the qualitative linear independence proofs of TheoremAand TheoremC(up to replacing the numerical threshold 10 *−*6 by a smaller absolute constant), it is actually possible to avoid all recourse to this differential algebra material § 3.2. It is however an unnecessarily convoluted route to insist on; more- over, some version of the theorems collected in § 3.2is indispensable in pursuing

11They may as well be termed the *successive minima* of the evaluation module, as in [Ber99] taking an inspiration from the Weierstrass gaps on algebraic curves.

any quantitative refinements to Diophantine measures of linear independence. We choose to use functional bad approximability in our main proofs as well, for the holonomy bounds in §§ 6–8, as that allows for cleaner arguments, and is actually (as far as we are aware) necessary for most of the general — qualitative! — holonomy bounds in the clean structural form in which we have stated them. We do observe, however, that such structural necessities do not concern the main *|φ* *′*

(0)*| > e* *σ* *m*case
of Theorem2.5.1itself, which does admit clean proofs not relying on any functional bad approximability theorems. (Remark6.0.16shows that the *|φ* *′*

(0)*| > e* *τ*(b)
case *must* make some special use of the ODE.) All this is discussed in § 7.7. The reader may compare the situation with the simpler § B, where no special information on the vanishing filtration jumps is relevant to the proof of the qualitative holonomy bound (B.0.1).

2.13.4. *Multiple variables unlock the Law of Large Numbers.* We next discuss how, in the *d → ∞* asymptotic modeled by independent and identically distributed random variables, we can exploit the full-measure subsets Ω *⊂* [0*,*1)
*d* and *I ⊂* *{*1*,...,m}* *d*. Historically, Diophantine approximation by multiple variables was the key to refining Liouville’s bad approximability theorem *|α − p/q|≫ q* *−*[Q(*α*):Q]

to Roth’s “best-possible” bad approximability measure *|α − p/q|≫εq* *−*2*−ε* (when the target *α* is algebraic and irrational). The purpose of the scheme¹² is to make the maximum use of the free parameters count in the application of Siegel’s lemma.
Having a multivariable auxiliary function *F* (*x₁,...,xd*) vanish to a high (*D₁,...,Dd*)-
weighted order *≥ ξd* at a point (0*,...,*0) means to vanish all monomials x n := *x* *n* 1 1 *··· x* *n* *d* *d* with *n₁/D₁* +*...* + *nd/Dd≥ ξd*. But as *d → ∞* and *Di→ ∞* with *t* *i*:= *ni/Di∈* [0*,*1], the Law of Large Numbers (in Chernoff’s form) for the P*d* sum*i*=1*ti≈ d/*2 of *d → ∞* uniform and identically distributed random vari- ables *ti∈* [0*,*1] shows that, with an 1 *−* exp(*O*(*−dε²*)) probability, *ξ* = 2 <u>1</u> *− ε* is the correct reasonable weighted vanishing order to attain by the parameter count in the Thue–Siegel lemma. (To contrast, the single variable construction only reaches the Liouville-strength vanishing order coefficient *ξ* = 1*/*[Q(*α*) : Q], and the two-variables p construction only reaches a vanishing order coefficient of about *ξ* = 1*/*(2 [Q(*α*) : Q]), giving the exponent in Siegel’s sub-Liouville theo- rem [Sie1921].) Further work of Wirsing [Wir71, see § 4.2], aimed at correcting Roth’s Cor- rigendum in [Rot55] regarding approximation of an algebraic number target by algebraic number approximants of a fixed degree over Q, pivoted around a refine- ment of the above Law of Large numbers, the *measure concentration property of* *d* <u>1</u> P*d* *the high-dimensional hypercube* [0*,*1], which states that not only *d i*=1 *t* *i*con- R₁ <u>1</u> verges in probability to the expectation E[*t*] = 0 *tdt* = 2 as *d →∞*, but further and more precisely, that with high asymptotic probability as *d →∞*, the random vector (*t₁,...,td*) *∈* [0*,*1] *d* has uniformly distributed components. This has a pre- cise meaning in our Theorem4.2.1below refining [Wir71, Lemma 13]: the *ε*-high discrepancy set (see Definition4.1.1)

*d*<u>1</u> *Bεd*:= t *∈* [0*,*1) : *∃*[*a,b*) *⊂* [0*,*1)*,* (*b − a*) *−* #*{i* : *ti∈ I} ≥ ε* *d*

12Found by Siegel, and attempted with partial success by Schneider [Sch36] prior to Roth’s work [Rot55].

has *d*-dimensional Lebesgue measure vol(*Bεd*) *≤* 100 exp *−ε⁴d/*300. This is ulti- mately the statistical property behind the rearrangement integral in our bound R₁ 2*πit ∗* <u>0</u> <u>2t · (log |φ(e)|) dt</u> *m ≤* *′* (2.13.5) log *|φ* (0)*|− τ*(b) discussed in § 2.4; this bound is a special case of Theorem6.0.2with e = 0*,l* = 0*,φ₀* = *φ*. We review in § 4the topic of measure concentration and large statistical devi- ations. These ideas are used not only to sift through the subsets Ω *⊂* [0*,*1) *d* and *I ⊂{*1*,...,m}* *d* in the make-up of the evaluation module *ED,* *I* Ω, but also to usefully limit the shape of the monomials P x n from the leading order jet of the *d*-variate aux- iliary function *F ∈*i*Q*i*f*i*∈* QJxK ∖ *{*0*}*. The former leads to the rearrangement integral; the latter two lead, in particular, to the refined denominators rate *τ*(b). We discuss in § 2.13.6the mechanism for both these improvements. As we have mentioned in § 2.3, for the case of basic denominator types as in Theorem2.5.1 (as well as in all the other holonomy bounds in §§ 6–7), the exact same denomi- nator saving comes through also by the single variable method (hence no measure concentration) of § 7; while the best general denominator term comes through in Theorem8.0.1, again by measure concentration. Although the proofs of Theo- rems6.0.2and8.0.1are described in different languages (one via the Thue–Siegel Lemma, the other via Bost’s slopes method), the ideas on treating denominators behind both proofs are the same, as is the scope for the further improvements in the denominators aspect. In all three proofs of our holonomy bounds in [CDT21, § 2], we used *d → ∞* for its automatic improvement of the Dirichlet exponent — namely, if *M* is the number of equations and *N* is the number of parameters, then *M/N* = *od→∞*(1), and hence the Dirichlet exponent *M/*(*N − M*) is also *od→∞*(1). In this paper, this aspect is shown again in (6.3.4), but for this particular point, *d →∞* is used only as a methodological feature of working with the most traditional form of the Thue– Siegel lemma. (AppendixBexplains how we could bypass the auxiliary coefficients size while sticking to the single variable module *ED*, in a form similar to the slopes method treatment in § 7.) The input from measure concentration is by far the more essential use of the high dimensions. The fine improvements in the numerator and denominator of the fraction (2.2.3) are however only relevant insofar that they also come with an *e* ⇝ 2 overall coeffi- cient reduction. We discuss next how this is achieved by exploiting, in the Dirichlet box principle, Lemma3.1.11on the Cartesian power structure of the vanishing fil- tration jumps, in the sense described in § 2.13.1. This point will also clarify the employment of the functional bad approximability results that we mentioned in § 2.13.3.

2.13.6. *The high-dimensional parameter count.*
P At the outset, to have an auxiliary function *F* := *Q*i*f*iin the range of the general evaluation module (*E*Ω *I,D* *,ψD*) to vanish to an order at least *α* at x = 0, involves solving *α*+ *d d* *∼ α* *d* */d*! linear equations in the *∼* vol(Ω)(*mD*) *d* unknown coefficients of the polynomials *Q*i. By Stirling’s asymptotic *d*! = *d* *d* */e* *d−o*(*d*), the maximal attainable vanishing order in the high-dimensional asymptotic *d → ∞* appears to be *α ∼ mdD/e*. This was why in [CDT21, § 2] we have the coefficient *e* in the holonomy bound that we established there with the hypercube choice Ω := [0*,*1) *d*. Had we used instead the

simplex choice

Ω := *{*(*t₁,...,td*) *∈* [0*,*1] : *t₁* +*...* + *td<* 1*},* vol(Ω) = 1*/d*!*,*

we would have entertained an asymptotic vanishing order as high as *α ∼ mD* (without the number *e* entering in as a coefficient); but in this case the functions
*Q*i(*φ*(*z₁*)*,...,φ*(*zd*)) would be far too big on the unit polycircle z = (*z₁,...,zd*) *∈*
T *d*. In such an approach, we would have only obtained an inadequately big ho- lonomy bound with (in the context) an exponentially larger numerator R such as supTlog *|φ|*, instead of the Nevanlinna growth characteristic *T* (*φ*) = T log + *|φ| µ*Haar. In the present paper, for a similar reason, we still use the hypercube shape Ω = [0*,*1) *d*, or more precisely, its measure-concentrated subsets Ω = *Pϵd*:= [0*,*1) *d* ∖ *Bϵd* for the auxiliary monomials exponents range. As we discussed above, we do rely on these statistically preponderant parts of the high-dimensional hypercube in order to get the refined growth integral (2.4.2); moreover, we will explain how we use these statistics to control the shape of lowest order terms in Siegel Lemma construction in order to obtain the denominators counterpart (2.5.6) of the refined growth integral. The Cartesian power situation is special for enforcing, as discussed in § 2.13.1, a Cartesian power structure (Corollary3.1.11) on the vanishing filtration jumps vectors *⊂* N *d* of *E*[0*,*1)*d,D*. These are in turn brought to exploit a certain automatic vanishing of many of the coefficients of the sought-for auxiliary function *F*. The simplest instance of this automatic vanishing is showcased in § B.2. Instead of directly solving for the vanishing of all the low-degree monomials of *F* (which we definitely need for the maximum modulus principle step when we carry out the higher-dimensional extension of step(iii)of § 2.12), we set up the Thue–Siegel lemma differently by focusing on the *mD* filtration jumps

0 *≤ u*(1) *< u*(2) *< ··· < u*(*mD*)

of the single-variable evaluation module *ED*. In the single-variable situation the procedure simply reduces to setting to zero the *x* *u*(*p*) coefficient *βu*(*p*)= 0 of *F* (*x*) for *p* = 1*,...,mD*. In general, for any subset *T ⊂* [0*,mD*] *d*, we write

*u*(*T*) := (*u*(*s₁*)*,...,u*(*sd*)) : (*s₁,...,sd*) *∈T∩* N
*d* *>*0*.* *I {*1*,...,mD}* *d* Then, in the measure-concentrated submodule *ED,*Ω*⊂ ED,* [0*,*1)*d* with vol(Ω) *>* 1 *−*100 exp *−ϵ⁴d/*300, we use our (*mD*) *d−o*(*d*) degrees of freedom in the auxiliary P P polynomials coefficients to construct a nonzero *F*(x) =i*Q*i(x)*f*i(x) = *β*nx n

with all auxiliary polynomials *Q*ihaving integer coefficients bounded by *e* *ϵdD* in absolute value, and in which (with a sufficiently small *δ ∈* (0*,ϵ*))

*β*n= 0 for all n *∈ u* [0*,* (*m − δ*)*D*] *d* *∪ u* (*m* + *δ*)*D·Bϵd,* (2.13.7)

provided *δ ∈* (0*,ϵ*) is small enough to have (*m − δ*)*/*(*m* + *δ*) *>* exp *−ϵ⁴/*400. For Theorem2.5.1when *|φ* *′*

(0)*| > e* *σ* *m*, and for some further forms of our bounds
that are discussed in § 7.7(which do cover, in particular, the ultimate application to TheoremA), it is technically possible to devise a proof directly out of this construction, and without appeal to the ideas of § 2.13.3. In any event, for our practical purposes in this paper, if the reader would like to further simplify the essential mental picture, it would be very reasonable to imagine at this point that the filtration jumps are as simple as possible, namely given by *u*(*i*) = *i −* 1. Such is for example the case with the classical Hermite–Pad´e systems that we discuss in § 3.3. The tenor of the functional bad approximability

theorems of § 3.2is that, for the purposes of many applications including ours, such an assumption is not far from being satisfied: the Chudnovsky–Osgood theorem, as we formulated in § 2.13.3, can be stated as the upper bound *u*(*mD*) *≤* (*m* + *ε*)*D* + *C*(*ε*), which is at most (*m* + *ϵ*)*D* for *D ≫* 1 if we assume *ε < δ < ϵ*. We observe as a statistical effect that the difference between *u*(*i*) and its lower bound *i −* 1 becomes negligible in the asymptotic analysis of *D → ∞* followed by *ϵ →* 0. Our gateway to the functional bad approximability theorems is through Andr´e’s holonomicity criterion (Corollary2.6.1; unless, as in the applications, the *f* *i*are *a priori* given holonomic), whose proof was outlined in § 2.12and laid out in full in § B. With the Chudnovsky–Osgood theorem, the previous construction reduces simply to attaining

*β*n= 0 for all n *∈* [0*,* (*m − δ*)*D*] *d* *∪* (*m* + *δ*)*D·Bϵd.* (2.13.8)

Whichever the approach, the routine for step(iii)of2.12is to examine the possibilities for a lowest-order nonzero coefficient *β* := *β*n*̸*= 0. On the one hand, as we discussed above, the Cartesian structure restrains n to be of the form

## n = (u(p₁),u(p₂),...,u(pd)), for some p₁,...,pd∈{1,...,mD}.

Since our Thue–Siegel lemma construction disposed of all the multi-indices (*p₁,...,pd*) in (*mD* + *δ*) *· Bϵd*lying in the *ϵ*-high discrepancy part of the hypercube, the above tuple (*p₁,...,pd*) must belong to the complementary part (*mD* + *δ*) *· Pϵd*of the statistically typical points. Heuristically speaking, the components *nj*= *u*(*pj*) of each lowest-order exponent vector n in the Taylor series of *F ∈* QJxK ∖ *{*0*}* are close — as *d →∞* followed by *ϵ →* 0 — to some ordering of the set

*{u*(*⌊mD/d⌋*)*,u*(*⌊*2*mD/d⌋*)*,...,u*(*⌊dmD/d⌋*)*}.*

In particular, the vanishing order in this auxiliary construction satisfies

X*d* ordx=0*F* = *|*n*|* = (1 + *o*(1)) *u*(*⌊jmD/d⌋*) *j*=1 X*d* *≥* (1 + *o*(1)) *jmD/d* = (1 + *o*(1))*mdD/*2*,* *j*=1

a notable improvement of the asymptotic vanishing order parameter *α ∼ mdD/e* in [CDT21, § 2]. This heuristic lower estimate does indeed match the accurate asymptotic for- mula from using the Chudnovsky–Osgood theorem and (2.13.8). The one (funda- mentally minor) technical point in arguing directly from (2.13.7), for the reader who may desire additionally here to forsake the theorems in § 3.2, is that — for the discrepancy theory purposes of our proofs — the uniform distribution
*{p₁,...,pd}≈{⌊mD/d⌋, ⌊*2*mD/d⌋,..., ⌊dmD/d⌋}* does not preserve the *≈* relation
upon applying *u* to both sides. This is however irrelevant to the above outline; all that matters is that the facts that *u*(*i*) *≥ i −* 1 and that (*p₁,...,pd*) has asymptoti- cally uniformly distributed components by themselves imply *|*n*|≥* (1+*o*(1))*mdD/*2.

2.13.9. *Effects on denominators.* We now discuss how to obtain the refined denom- inators saving in Theorem6.0.2, and by extension, in Theorem8.0.1. To illustrate the idea, we use the construction (2.13.8) contingent upon the Chudnovsky–Osgood theorem, and we consider the lexicographically minimal term *β* x
n in *F*(x) among

all the terms of the minimal total degree *n* = *|*n*|*. Thus n *∈* (*m* + *δ*)*D·Pϵd*, and *F* is a Q[x]-linear combination of *f*i, where every i *∈ I* is *balanced*, namely each *i₀ ∈{*1*,...,m}* occurs about *d/m* times among all *ij,*1 *≤ j ≤ d*. The denominator of the nonzero rational number *β ∈* Q *×* divides the lowest common multiple of the denominators of the x n terms in all formal functions from the modules Q[x]*f*i, as i *∈ I* ranges over the balanced multi-index sets. The particular form of the denom- inators assumed in Theorem2.5.1— with the types of *f₁,...,fm*being “from best to worst” in this order — implies that said lowest common multiple formally agrees asymptotically with the x n coefficient of *f*i0, where i₀ is a balanced multi-index arranged in nondecreasing order. This observation yields our denominator saving term *τ*(b) as a “finite rearrangement integral” (2.5.6). In general, there is not a single particular i to make the asymptotic denominator of *β*; this “collective i₀” is rather the formal effect of working only with the balanced i, which — as an- other effect of the measure concentration¹³ advantage of *d →∞* — are statistically preponderant in *{*1*,...,m}* *d*.

2.13.10. *Complex-analytic tools.* The maximum principle can be replaced by the Poisson–Jensen formula (§ 8.2.11or [CDT21, § 2.4]) or enhanced by seeking the optimal quotient representation *φ* = *v/u* by holomorphic functions *v,u ∈ O*(D) with *u*(0) = 1 (§ B.3and [CDT21, § 2.3]). But in the *d → ∞* asymptotic we discussed in § 2.13.6, a better holomorphic dampener than *u*(*z₁*)
*D* *··· u*(*zd*) *D* to use in the multivariable analytic function *F* (*φ*(*z* Q 1 )*,...,φ*(*zd*)) would be to take a suitable power of the discriminant polynomial1*≤i<j≤d*(*zi− zj*), which is very small on the part of the torus z = (*z₁,...,zd*) *∈* T *d* where the set *{z₁,...,zd}* has a non-small discrepancy from the uniform measure *µ*Haarof the circle T. This was the *ad hoc* method in [CDT21, § 2.5], which fits here the most naturally into the cross-variables integration scheme stemming from § 2.13.6, ultimately leading into the bound (2.13.5). This is our treatment in § 6.5. In § 8.2.11, we give a second treatment based on the Poisson–Jensen formula. The further refinements that we mentioned in § 2.3are based on the following idea. If we consider another holomorphic mapping *ψ* : (D*,*0) *→* (C*,*0) also having all *ψ* *∗* *f* *i∈M*(D), we may replace a subset of the *φ*(*zj*) in *F* (*φ*(*z₁*)*,...,φ*(*zd*)) by *ψ*(*zj*), and carry out a similar analysis thus using the combined analytic maps *φ* and *ψ*. To use *φ* for *j ∈ S₁* and *ψ* for *j ∈ S₂*, for some partitioning *{*1*,...,d}* = *S₁ ⊔ S₂* of the indexing set into proportionally large subsets *S₁* and *S₂*, observe that upon taking our holomorphic dampener to be a suitable power of Y Y (*zi− zj*) (*zi− zj*)*,* 1*≤i<j≤d,i,j∈S₁* 1*≤i<j≤d,i,j∈S₂*

the main contribution to the growth of the auxiliary function pullback on T *d* comes from the part of the torus z *∈* T *d* where *both* sequences (*zj*)*j∈S*1and (*zj*)*j∈S*2have a small discrepancy from the uniform distribution on the circle T. The point is that, when we estimate the leading-order x n coefficient *β* by the analytic method, only the variables indexed by *j ∈ S₁* use *φ* while the variables indexed by *j ∈ S₂* use *ψ*. We select the partition so as to minimize the upper bound from maximum principle over z *∈* T *d*. For a given *φ*, we may certainly take our second (or, repeating the procedure, our “next”) map to be *ψ*(*z*) := *φ*(*rz*) for an arbitrary 0 *< r <* 1. As far

|13Here basically|to the maximality|of the central|
|---|---|---|
|Lemma6.2.4.|||

amounting multinomial coefficients, cf.

as *φ* is not univalent, we prove that depending on the size of *nj*, one may choose for the variable *zj*a certain optimal radius *r* = *r*(*nj*) *∈* (0*,*1) to obtain a strictly better estimate. This is the idea behind the improvement from the bound (2.13.5) to the full Theorem6.0.2.

2.13.11. *A dynamic box principle or a finer Geometry of Numbers.* The basic sketch given in § 2.12was grounded in a “static” Thue–Siegel lemma construction: find- ing a nonzero auxiliary function *F ∈ ED*, then arguing “by extrapolation” from putting together the arithmetic and the analytic properties of the lowest-order nonzero coefficient *β ∈* Q
*×*. This simple-minded procedure is insufficient for ob- taining the original holonomy bound (2.1.1) by a single-variable analysis, because in the Thue–Siegel lemma of § 2.12it is impossible to attain a small Dirichlet expo- nent *M/*(*N − M*) *< c* all the while having a near-maximal vanishing order *M≈N*. In [CDT21, § 2] we exploited the decaying Dirichlet exponent under *d → ∞* (in the present paper, this is the step (6.3.4)), making the issue go away in the high- dimensional analysis. As the Bost–Charles work [BC22] made it abundantly clear, it is possible to prove (2.2.3), even with the coefficient reduction *e* ⇝ 2, by one- dimensional methods once the rudimentary Thue–Siegel lemma is replaced by a sufficiently precise arrangement of the pigeonhole or Minkowski arguments. Our Appendix § Bgives an essentially elementary such proof based on the dynamic box principle technique of Perelli and Zannier [PZ84, Lemma 1]. This may be also read as an introduction to Bost’s slopes method framework, whose idea is very similar but cast into the language of Hermitian vector bundles over Spec Z, and which is the content of § 7. *△*

We now discuss the more specific ideas for the proofs of Theorems7.0.1,7.1.6, and7.1.13via Bost’s method of slopes. Common ingredients (with the simplifica- tion applied to a single variable situation) are §§ 2.13.3and2.13.10.

2.13.12. *Bost’s slopes method with ingredients from Bost–Charles* [BC22]*.* We adapt the notation from § 2.13.1to consider a filtered Z-module *ED* and an evaluation homomorphism *ψD*. (In the bulk of § 7, we opt to rather work with *x¹*
*−D* *ED* as that allows for a more natural identification with the global sections of a certain ample line bundle; for simplicity here, we stick to the positive degree monomials, like we do in one of our more elementary slopes method variations in § 7.5.) We

(*n*) th
let *ED ⊂ ED* to denote the *n* vanishing order filtration, namely the submodule consisting of those elements whose image under *ψD*vanishes to order at least *n* at *x* = 0. The evaluation homomorphism *ψD*: *ED,→* QJ*x*K then induces a set

(*n*)
of *monomorphisms ψD*on the graded quotients. Once one endows *ED* with a Euclidean lattice structure, one can define an *arithmetic degree* of the underlying

(*n*)
Hermitian vector bundle *ED*, and the *heights* of the evaluation maps *ψD*. (Doing this involves fixing a lattice of QJ*x*K and endowing it with a pro-Euclidean struc-

(*n*)
ture. This then defines the local and global heights of *ψD*following [Bos20, § 1.4.3]. We stick to the natural lattice choice, namely ZJ*x*K with pro-Euclidean structure induced from using *{x* *n* *}* *N* *n*=0 *−*1 for an orthonormal basis of each finite-dimensional quotient RJ*x*K *x* *N* RJ*x*K of RJ*x*K.) Bost’s slopes inequality (7.2.14) provides an upper bound on the arithmetic

(*n*)
degree of *ED* in terms of the heights of the evaluation maps *ψD*. In [Bos01, Bos04], Bost proved various algebraicity criteria in arithmetic-geometric settings

similar to § 2.1. His methods combined a crude version of the global arithmetic Hilbert–Samuel formula, used as a lower bound on the arithmetic degree of *ED*, with local complex and *p*-adic analysis tools, employed to devise place-by-place upper

(*n*)
bounds on all the local heights of all the evaluation maps *ψD*. The algebraization results then sift out from the slopes inequality under the *D →∞* asymptotic. The recent work of Bost and Charles [BC22] is written (in part) under the framework of Bost’s theory [Bos20] of theta invariants of infinite-dimensional Hermitian vector bundles over arithmetic curves, but one can certainly interpret the arguments in the language of the more rudimentary slopes method. We stick to the latter choice because the convexity enhancements in § 7.1seem to be more of an analytic than a geometric nature, and we do not attempt here to include these into the theory of the theta invariant. The main ingredients of the proofs of the bounds (2.2.4) and (2.2.5) are the arithmetic Hilbert–Samuel formula for the exact asymptotic arithmetic degree of *ED*, and a choice of the Euclidean structure giving rise to *ED* based upon optimizing

(*n*)
the complex analysis of the archimedean local heights of *ψD*. The latter relies on the standard tools of the subject: the Poincar´e–Lelong and Poisson–Jensen formulas. One technical point in Bost and Charles’s theory [BC22, § 4], needed for carrying out the arithmetic intersection number computations, is to extend the scope of the classical Arakelov theory to allow for Green functions and Hermitian metrics that are not necessarily smooth but have, in Bost and Charles’s terminology, a *C* b∆ regularity: a condition [BC22, Def. 4.1.1] related to using continuous Green functions locally of bounded variation. We use this framework in §§ 7,8.

2.13.13. *Varia.* To prove Theorem7.0.1, we use the same Euclidean norm on *ED ⊗*Z R as alluded to in the final paragraph of § 2.13.12; and we adapt the same complex
(*n*)
analytic estimates on the archimedean local heights of *ψD*. On the other hand, based on the denominator type (7.0.1), we choose a new Z-sublattice of *ED ⊗*ZQ to optimize the comparison between the arithmetic degree of *ED* and the combined

(*n*)
non-archimedean heights of all the evaluation maps *ψD*involved in the slopes inequality (7.2.14). The latter brings out the vanishing filtration jumps sets § 2.13.1 of the evaluation module, and this is where the theorems from § 3.2(as summarized by § 2.13.3) are used in this method also. The extra input for Theorem7.1.6rests on the idea of § 2.13.10with the multiple holomorphic maps *φ,ψ,...* for devising sharper estimates on the vari-

(*n*)
ous archimedean local evaluation heights *h∞*(*ψD*) in accordance with the range of *n/D*. We stick to the choice *ψ*(*z*) = *φ*(*rz*) derived from a single holomorphic ambience *φ* : D *→* C, where the convexity property in log*r* for various Nevanlinna- style growth characteristic functions implies that, in the multivalent case, there is always some improvement from every single intermediate radius *r ∈* (0*,*1]. Ulti- mately this leads to the limiting form in Theorem7.1.10, where the total convexity saving is presented as a *dr/r* integral over *r ∈* [0*,*1] of the square of an analog of the Ahlfors–Shimizu covering area function. Such a principle applies to a number of variations of the Nevanlinna characteristic of a meromorphic map that could be used for the principal term of the holonomy bounds, including the traditional Ahlfors–Shimizu characteristic figuring in [BC22, Prop. 5.4.5]; more significantly for us (see Ex.8.1.16for an illustrative comparison), it holds for the Bost–Charles

characteristic that we define in § 7.1.2(sticking for simplicity to the most basic case that we use of a holomorphic mapping D *→* C). We remark on the other hand that once we involve this new improvement on the archimedean local evaluation height bounds from using a finite set of intermediate radii *r*, Bost and Charles’s choice of Euclidean norm on *ED ⊗*ZR is no longer the optimal in general (unless *φ* is univalent). We propose in Theorem7.6.4a heuristically optimal choice (see Remark7.6.7) for the Euclidean norm. *△*

3. Filtered evaluation modules and Functional Transcendence In this section, we develop the structure of the vanishing filtration jumps of
the multivariable evaluation modules of auxiliary polynomial functions that we described in § 2.13.1. Their formalism and the basic facts are collected in § 3.1, where we prove the commutativity in the formation of Cartesian products and vanishing filtration jump exponent vectors of the evaluation modules. In § 3.2, we survey some of the literature on the classical Shidlovsky lemma from the historical proof [Shi59] of the Siegel–Shidlovsky theorem on special values of *E*-functions, and the deeper work of Chudnovsky and Osgood on the functional Schmidt subspace theorem — *Kolchin’s problem* — in differential algebra. This finer information simplifies the statements and proofs of our arithmetic holonomy bounds, and it is furthermore indispensable for any refinements to quantitative linear independence measures and Diophantine inequalities. We do nevertheless remark that, following indications in § 7.7, one could in principle dispense with the differential algebra theorems for the particular *qualitative* linear independence proofs in this paper. Finally, just to give a sense of completeness and a proper historical context, we collect in § 3.3some of the most basic examples of perfect Pad´e approximants to holonomic functions, which can be considered as a prototype and an introduction to the functional bad approximability theorems collected in § 3.2.

3.1. The evaluation module for Cartesian products. We formalize the dis- cussion of § 2.13.1.
3.1.1. *Evaluation module.* Consider a bounded Lebesgue-measurable subset Ω *⊂* [0*, ∞*) *d* and a finite indexing set *I*. In practice we will think of *I* as a subset of *{*1*,...,m}* *d*
, and so we will use the boldface notation for the index elements i *∈ I*. We fix for the time being an *I*-tuple of Q(x)-linearly independent formal power series *f* i

(x) *∈* QJxK*,* x := (*x₁,...,xd*)*,* i *∈ I.*
*The finite-rank free* Z*-modules in the following will all depend on the given function* *f* i *, which will be considered as fixed and dropped from the notation.*

Definition 3.1.2. The *evaluation module* (*ED,* *I* Ω*,ψD*) defined by the data ((*f*i)*i∈I*; *D*; Ω)

is a pair of a finite-rank free Z-module *ED,* *I* Ωtogether with a Z-module homomor- phism *ψD*: *ED,* *I* Ω*→* QJxK, constructed as follows. For *ED,* *I* Ω, take the Z-linear span of all *I*-tuples of monomials x k(i) with k(i) *∈* (*D ·* Ω)*∩* Z *d* for all i *∈ I*. For *ψD*, we take the Taylor series development map Z-linearly generated on the basis by the Taylor expansion of x k(i) *f* i

(x):
*ψD*: *ED,* *I* Ω*⊗*ZQ*,→* QJxK*,* x k(i) *7→* x k(i) *f* i

(x) *∈* QJxK*.*

The evaluation map *ψD*is an *injective* homomorphism, precisely by the Q(x)- linear independence we assumed on the *I*-tuple *f*i(x) *∈* QJxK.

3.1.3. *Evaluation filtration.* Consider the filtration of the infinite-dimensional Q- vector space QJxK of formal power series in *d* commuting variables x := (*x₁,...,xd*), obtained by firstly grading the monomial basis x
n by the total degree *|*n*|* := *n₁* + *...* + *nd*, and then filtering the *n*+ *d−* *d−* 1 1 -dimensional Q-vector space homogeneous piece of degree-*n* elements by the lexicographical ordering of the exponents n = (*n₁,...,nd*) with *|*n*|* = *n*:

m *≺* n *⇐⇒* either *|*m*|<|*n*|*, or *|*m*|* = *|*n*|* and m precedes n lexicographically*.*

We denote the successor function of this total ordering by n *7→* n +. The resulting filtration on [ QJxK =: *F* = *F*

(n)
n*∈*N *d* *, ≺*

(n) (n + ) *∼*
is split and *maximal*: the successor quotient Q-vector spaces *F /F* = Q are n (n) (n + ) one-dimensional with basis the class of the unique monomial x in *F* ∖ *F*. Using the monomorphism *ψD*: *ED,* *I* Ω*,→ F*, the (N *d* *, ≺*)-filtration on *F* induces an (N *d* *, ≺*)-filtration on the Q-vector space *ED,* *I* Ω*⊗*ZQ: *I,*(n) *−*1 (n) *I* *ED,*Ω:= *ψDF ⊂ ED,*Ω*⊗*ZQ*.*

The monomorphism *ψD*: *ED,* *I* Ω*,→ F* induces a *monomorphism* on the graded successive quotients:

(n) *I,*(n) *I,*(n
+ ) (n) (n+) *ψD*: *ED,*Ω*/ED,*Ω*,→ F /F.*

and since the codomain of this monomorphism is the one-dimensional Q-vector

(n) (n + )
space *F /F*, it follows that

*d I,*(n) *I,*(n + ) *∀*n *∈* N*,* dimQ*ED,*Ω*/ED,*Ω*∈{*0*,*1*}.* (3.1.4)

The sum of all those *{*0*,*1*}* dimensions equals dimQ(*ED,* *I* Ω*⊗* Q) = rank (*ED,* *I* Ω). It follows that the *vanishing filtration jumps* set n+o *I d I,*(n) *I,*(n) *d* *VD,*Ω:= n *∈* N : dimQ*ED,*Ω*/ED,*Ω= 1 *⊂* N

satisfies *I I I,*(n + ) *I,*(n) *I* #*VD,*Ω= rank(*ED,*Ω)*,* and *ED,*Ω= *ED,*Ωfor n *∈V /D,*Ω*.* (3.1.5)

The *≺* filtration also shows that n *∈VD,* *I* Ωare exactly the exponents that occur in the monomials x n in the leading order jet *|*n*|* = ordx=0(*F*) of some nonzero element *F ∈ ψDED,* *I* Ω) ∖ *{*0*}*. We have proved:

Lemma 3.1.6. *Under the total ordering* (N *d* *, ≺*) *and the above premise of the* Q(x)*-linear independence of the power series* (*f*i)i*∈I, there are precisely* rank (*ED,* *I* Ω) *exponent vectors* n *∈* N *d* *for which there exists a nonzero element G ∈ ψDED,* *I* Ω) *⊂* QJxK *whose ≺-minimal exponent monomial is c*x n *for some nonzero c ∈* Q *×* *.* *Furthermore, for any G ∈ ψDED,* *I* Ω) ∖ *{*0*} of* x = 0 *vanishing order n, and* *for any nonzero monomial c*x n *in G of the minimal degree |*n*|* = *n, there exists an* *F ∈ ψDED,* *I* Ω) *with ≺-minimal monomial* x n *.*

3.1.7. *Cartesian products.* Consider two bounded Lebesgue-measurable subsets Ω₁ *⊂* [0*, ∞*) *d* 1and Ω₂ *⊂* [0*, ∞*)*d*2, a positive integer *D ∈* N
*>*0, two respective index sets *I₁* and *I₂* as above, and for each *h ∈ {*1*,*2*}*, two respective *Ih*-tuples of

(*h*) (*h*)
Q *x₁,...,x* *d* *h* -linearly independent formal power series *{f*i*}*i*∈I*1*, {g*j*}*j*∈I*2. These

(*h*) *Ih* (*h*)
respective data sets define two evaluation modules *ψD*: *ED,*Ω *h* *,→* QJx K, as well as a (*d₁* + *d₂*)-variable evaluation module *ED,* *I* 1 *×* Ω *I* 12 *×*Ω2, the *Cartesian product*, defined by the Q(x

(1) *,* x
(2) )-linearly independent (*I₁ × I₂*)-tuple of formal power
series *f*i(x)*g*j(y). There is hence a tautological Z-module isomorphism

|I₂|≃ I₁×I||
|---|---|---|
|Ω||Ω ×Ω|
|i∈I ,j∈I|i|j (i,j)∈I|
||I ×||
|D|ΩI|×Ω|
|I₁|I₂||

*I₁* *ED,*Ω 1 *× ED,* 2 *−→ ED,* 12 2 *,* (3.1.8) (*f*i(x)*,g*j(y)) 1 2 *7→* (*f* (x)*g* (y)) 1 *×I*2 *,*

under which the evaluation map *ψ* : *ED,* 1 12 2 *,→* QJx

(1) *,* x
(2) K of the product
commutes with the product of the evaluation maps

(1) (2) (1) (2)
(*ψD,ψD*) : *ED,*Ω 1 *× ED,*Ω 2 *,→* QJx*,* x K*.*

In combination with Lemma3.1.6, this remarks leads to the following key result, which we can most succinctly express by saying that the formation of Cartesian products of evaluation modules commutes with the formation of their vanishing filtration jumps.

Lemma 3.1.9. *Fix the* Q(x

(1) )*-linearly independent I₁-tuple f*i(x
(1) ) i*∈I*1 *and*
*the* Q(x

(2) )*-linearly independent I₂-tuple g*j(x
(2) ) j*∈I*2 *. Under the notation and*
*premises of the current § 3.1, the vanishing filtration jumps of the associated eval-* *uation modules satisfy* *VD,* *I* 1 *×* Ω *I* 12 *×*Ω2= *VD,* *I* 1 Ω1*×VD,* *I* 2 Ω2*,* (3.1.10) *as subsets of* N *d* 1 +*d*2 = N *d* 1*×* N*d*2*.*

In view of the importance of this basic lemma for the sequel, we give two proofs.

*First proof of Lemma3.1.9.* By (3.1.5) and (3.1.8), the two sets in the asserted equality (3.1.10) are finite and of the same cardinality

rank (*ED,* *I* 2 *×* Ω *I* 12 *×*Ω2) = rank (*ED,* *I* 1 Ω1) rank (*ED,* *I* 2 Ω2)*.* It therefore suffices to prove that one of these sets is contained by the other. But

*VD,* *I* 1 Ω1*×VD,* *I* 2 Ω2*⊆VD,* *I* 1 *×* Ω *I* 12 *×*Ω2

is made clear by the following product construction. For any pair n₁ *∈VD,* *I* 1 Ω1*⊂* N *d* 1

and n₂ *∈VD,* *I* 2 Ω2*⊂* N *d* 2, there exist by definition two auxiliary function evaluations

*G₁*(x

(1) ) *∈ ψDED,*
*I* 1 Ω1*⊂* QJx

(1) K and *G₂*(x
(2) ) *∈ ψDED,*
*I* 2 Ω2*⊂* QJx

(2) K such
that n₁ is the *≺*-minimal exponent in *G₁*(x

(1) ) = *c₁·*(x
(1) ) n1 +*...* among the totally
ordered exponent set (N *d* 1 *, ≺*), and n₂ is the *≺*-minimal exponent in *G₂*(x

(2) ) =
*c₂ ·* (x

(2) ) n2 +*...* among the totally ordered exponent set (N
*d* 2 *, ≺*). Consider then the product *G*(x

(1) *,* x
(2) ) := *G₁*(x
(1) )*G₂*(x
(2) ) *∈* QJx
(1) *,* x
(2)
K*.*
By construction of the Cartesian product, we see that *G* belongs to the evaluation range *ψDED,* *I* 2 *×* Ω *I* *×*Ω. It has the nonzero coefficient *c₁c₂ ∈* Q *×* in the multidegree

(n₁*,*n₂) *∈* N *d* 1*×* N*d*2= N*d*1 +*d*2. We claim that for the (N*d*1 +*d*2*, ≺*) total ordering of the exponents, this is the minimal multidegree in *G*. It is certainly of the minimal possible vanishing order *|*n₁*|* + *|*n₂*|*, for by definition of *≺* the factor power series *G₁* and *G₂* have respective vanishing orders *|*n₁*|* and *|*n₂*|*. Now the monomial degrees (u*,*v) in *G* having the minimal possible order *|*u*|* + *|*v*|* = *|*n₁*|* + *|*n₂*|* have, by *|*u*|≥|*n₁*|* and *|*v*|≥|*n₂*|*, partial degrees *|*u*|* = *|*n₁*|* and *|*v*|* = *|*n₂*|*. We have n₁ *⪯* u and n₂ *⪯* v. By the definition of the lexicographical ordering, if (u*,*v) *̸*= (n₁*,*n₂), it follows that (n₁*,*n₂) *≺* (u*,*v). Hence, through the example of *G*(x

(1) *,* x
(2) ) =
*c₁c₂ ·* (x

(1) ) n1 (x
(2) ) n2 +*...*, we have found that (n₁*,*n₂) *∈VD,*
*I* 1 *×* Ω *I* 12 *×*Ω2, and in this way we have proved the requisite inclusion *VD,* *I* 1 Ω1*×VD,* *I* 2 Ω2*⊆VD,* *I* 1 *×* Ω *I* 12 *×*Ω2. □

*Second proof of Lemma3.1.9.* We can also directly see the reverse inclusion,

||I ×|I|||
|---|---|---|---|---|
|i∈I₁, j∈I₂|ΩI ×Ω i,j|Ω j|ΩI ×Ω||
|||n|||
|| n x =0|(1) (2)|(1) n|(1) k I||
|I||I ×|I|Ω I|
|Ω||ΩI ×Ω|Ω|Ω|

(2) (1) (1) (2) I ×

*VD,* 1 12 2 *⊆VD,* *I* 1 Ω1*×VD,* 2 2 *.*

Let X *F*(x

(1) *,* x) = *Q* (x*,* x
(2) )*f*i(x)*g* (x) *∈ ψDED,*
1 12 2

be an arbitrary auxiliary function evaluation of the Cartesian product module, with (N *d* 1 +*d*2 *, ≺*) minimal monomial *β ·* (x

(1) ) n1 (x
(2)
)2. Then
<u>1 ∂</u> *|*n2n o 1

(2) (2)
*F*(x*,* x) = *β ·* (x) +*... ≺*-higher terms*,* n₂! (*∂*x)2

for the monomials of this specialization are exactly the *γ ·* (x) such that *γ ·* (x

(1) ) k (x
(2) ) n2 are monomials from *F*(x
(1) *,* x
(2) ). In this way, n₁ *∈VD,*
1 1. Sim- ilarly, n₂ *∈ VD,* 2 2, and the requisite inclusion *VD,* 1 12 2 *⊆ VD,* 1 1 *×VD,* 2 2 is proved. □

We record the main corollary we will use.

Corollary 3.1.11. *Consider a positive integer D ∈* N*>*0*and an m-tuple f₁,...,fm* *in* CJ*x*K *of* C(*x*)*-linearly independent formal power series. For these data, there* *exists a sequence* 0 *≤ u*(1) *< ··· < u*(*mD*)

*of mD non-negative integers such that the following holds for every d* = 1*,*2*,*3*,...:* *In every nonzero formal power series of the shape* X *F*(x) := *Q*i(x)*fi*1(*x₁*)*··· fid*(*xd*) *∈* CJ*x₁,...,xd*K ∖ *{*0*},* i*∈{*1*,...,m}d*

*where Q*i(*x₁,...,xd*) *∈* C[*x₁,...,xd*] *are polynomials having all their partial degrees*
deg*x* *j* *Q*i*< D, all monomials β*x n *with minimal total degree |*n*|* = *n₁* +*...* + *nd* *have* *d d* n *∈* 0 *≤ u*(1) *< ··· < u*(*mD*) *⊂* N*.*

*{*1*,...,m}* *Proof.* Take the evaluation module *ψD*: *ED,* [0*,*1) *,→* QJ*x*K defined by the Q(*x*)- *{*1*,...,m}* linearly independent power series *f₁,...,f∈*QJ*x*K. Clearly, rank *ED,* [0*,*1) = *mD*. We define *{*1*,...,m}* 0 *≤ u*(1) *< ··· < u*(*mD*) = *VD,* [0*,*1) *⊂* N

to be the vanishing filtration jumps for this single-variable evaluation module. By Lemma3.1.9, it then follows for each *d* = 1*,*2*,*3*,...* that the Cartesian *d*-th power *{*1*,...,m}* *d* evaluation module *ED,* [0*,*1)*d* *,ψD*defined by the Q(*x₁,...,xd*)-linearly indepen- dent formal power series *f*i(*ξ*) := *fi*1(*x₁*)*··· fid*(*xd*) has vanishing filtration jumps at exactly the *d*-th Cartesian power set

*{*1*,...,m}* *dd* *d* *VD,* [0*,*1)*d* = 0 *≤ u*(1) *< ··· < u*(*mD*) *⊂* N*.*

The result now follows by Lemma3.1.6. □

3.2. Functional bad approximability. When the functions *f₁,...,fm∈* QJ*x*K are holonomic, it turns out possible to almost completely determine the *mD* vanish-
*{*1*,...,m}* ing filtration jumps of the ensuing univariate evaluation module *ED* := *ED,* [0*,*1). This is the content of the Chudnovsky–Osgood theorem3.2.13, which can be seen as a functional analog for holonomic functions of the Roth–Schmidt bad approx- imability theorem. The roots of all of this are in Hermite’s memoir (discussion in § 3.3below) on the exponential function and the transcendence of the number *e*.

Basic Remark 3.2.1. For the system *{f₁,...,fm}* = *{e* *α*1 *x* *,...,e* *αmx* *}* of pairwise distinct exponential functions, Hermite [Her1893], in a letter published in 1893 (after having published similar formulas already in [Her1874]), found the explicit C[*x*]-linear combination of the maximal *x* = 0 vanishing order for an arbitrary degree vector (*D₁,...,Dm*) *∈* N *m* : Z

|m α x||
|---|---|
|D +1 i|i i|
|i=1||
|−1+P (D +1)|P (D +1)|

*xz* X <u>e µHaar(z)</u> *i* (*z − α₁*)*D*1+1*···*(*z − αm*)*m* =: *P* (*x*)*e, R >* max *|α |,* *|z|*=*R* <u>1</u> *m* *i*=1 *i* *m* *i*=1 *i* = *x* + *O x,* (*D₁* +*...* + *Dm*+ *m*)! (3.2.2) This follows upon unfolding the residue calculus of the complex contour integral and finding the thus-explicitable polynomials *P₁,...,Pm*to have the *exact* degrees deg*Pi*= *Di*. The right-hand side of (3.2.2) follows by *Di*partial integrations upon computing the integrand residues at the poles *z* = *α₁,...,αm*in the bounded component of C ∖ *{|z|* = *R}*; on the other hand, the *x* = 0 exact vanishing order development (3.2.2) follows by computing the residue at the unique pole *z* = *∞* in the complementary component. Having for these particular polynomials — the so-called *type I Hermite–Pad´e approximants* — the exact degrees deg*Pi*= *Di* (which can furthermore be taken completely arbitrary), and this exact vanishing order (3.2.2), proves by an argument similar to the proof of Lemma3.1.6that for *arbitrary* polynomials *Q₁,...,Qm∈* C[*x*], the strongest possible form of (rational) functional bad approximability is in place:

X *m* ord*x*=0(*Q₁f₁* +*...* + *Qmfm*) *≤* (deg*Qi*+ 1) *−* 1*.* (3.2.3) *i*=1

Mahler [Mah68] termed such systems *perfect*, and found a few other examples (inci- dentally obtainable from Hermite’s formula by a substitution and a limit [Chu83b, page 331]), including the binomial system

*{*(1 *− x*) *α*1 *,...,* (1 *− x*) *αm* *},* when all *αi− αj∈/* Z*,* (3.2.4)

and, under the additional constraint¹⁴ *D₁ ≤ D₂ ≤···≤ Dm*, the logarithm sys- tem [Mah19b,Jag64]

*{*1*,*log(1 *− x*)*,*log²(1 *− x*)*,...,* log *m−*1 (1 *− x*)*}.* (3.2.5)

In [Mah53], Mahler used the explicit linear forms for the system (3.2.5) to prove the explicit inequality *|π − p/q| > q* *−*42 for all positive integers *p,q ≥* 2. Gregory Chudnovsky [Chu79,Chu83b,Chu83a] has used (like Thue, Siegel, and Baker be- fore him, cf. § 3.3.3) the systems (3.2.4) and ( p

3.2.5) to derive excellent effective
irrationality exponents for suitable roots *n* *b/a* from rational numbers, as well as for logarithms of rational numbers. A fairly general class of perfect systems are the *Angelesco–Nikishin systems* [Ang1919,Nik80,Sor96,NS91] in the theory of the Cauchy transform and orthogonal polynomials; their perfection was proven in full generality by Fidalgo Prieto and L´opez-Lagomasino [FPLL11a,FPLL11b]. The fact that the Pad´e approximants to the polylogarithm system *{f₁,...,fm}* = *{*1*,*Li₁*,*Li₂*,...,* Li*m−*1*}* turn out to be Angelesco–Nikishin systems was at the root¹⁵ of Ball and Rivoal’s work [Riv00,BR01] on the arithmetic of zeta values. In the particular case *D₁* = *···* = *Dm*= *D −* 1, we can equivalently express the functional bad approximability property (3.2.3) into the framework of § 3.1: it precisely means that the evaluation module *ED* has the vanishing filtration jumps set *{*1*,...,m}* *VD,* [0*,*1) = *{*0*,*1*,...,mD −* 1*}.* (3.2.6)

*△*

In differential algebra, as we briefly indicated in § 2.13.3, Kolchin [Kol59] proved an analog of Liouville’s Diophantine inequality, and asked¹⁶ for an analog of the fundamental theorem on algebraic numbers that Roth had proved four years prior:

Problem 3.2.7 (Kolchin’s Problem). *Given a non-rational formal power series* *solution f ∈* CJ*x*K ∖ C(*x*) *of some linear ODE L*(*f*) = 0 *over* C(*x*)*, to prove that* (2 +*ε*) max(deg *P,* deg*Q*) +*Oε,f*(1) *is the highest x* = 0 *vanishing order possible for* *the error f*(*x*) *− P*(*x*)*/Q*(*x*) *in any rational function approximation.*

In fact, Kolchin’s setup was more general and not limited to linear ODEs; he worked in an arbitrary nontrivial valued differential field, and his Liouville inequal- ity [Kol59, § 5] thus also applied to arbitrary (nonlinear) ODEs over C(*x*). The first such result, weaker than Kolchin’s, appears to be Maillet’s [Mai1906, page 266]. In terms of our evaluation modules in § 3.1, Kolchin’s Liouville-type result for the case of a formal power series solution to an *r* th order linear ODE *L*(*f*) = 0 can be expressed by saying that the 2*D* vanishing filtration jumps in the module defined by *{f₁,f₂}* = *{*1*,f}* are contained by *{*0*,*1*,...,rD* + *OL*(1)*}*. His (implicit) Roth-type conjecture is that they should in fact be contained by *{*0*,*1*,...,* (2 + *ε*)*D* + *Oε,L*(1)*}* for every *ε >* 0. Independently in the same year, Shidlovsky [Shi59] (see also [Shi89, § 3.5, Lemma 8], [Lan66, § VII.3], or [Mah76, § 4]) discovered a more accurate form of the functional

14Sometimes termed *weak perfection*. 15As a starting or inspiration point, even though they ultimately devised a different (but related) function system, see [FR03, Th´eor`eme 1] or [Fis04, § 2.4]. 16From [Kol59]: “It remains to make the obvious remark, in view of the deep Thue–Siegel– Roth improvement of Liouville’s theorem (see K. F. Roth, Mathematika vol. 2 (1955) pp. 1–20), that it would be desirable to obtain a similar improvement in the present theorem.”

Liouville inequality in the case of linear ODEs over C(*x*), and used it to complete the main results of Siegel’s algebraic independence theory [Zan14,Sie49] for special values of *E*-functions. We reformulate Shidlovsky’s lemma into our language of the vanishing filtration jumps.

Theorem 3.2.8 (Shidlovsky). *For the case of a system {f₁,...,fm} whose* Q(*x*)*-* *linear span is m-dimensional and closed under the derivation d/dx, there exists a* *constant C* = *C*(*f₁,...,fm*) *such that, for every D ∈* N*>*0*, the vanishing filtration* *{*1*,...,m}* *jumps of the evaluation module ED,* [0*,*1) *satisfy*

*{*1*,...,m} {*1*,...,m}*
*VD,* [0*,*1) *⊆{*0*,*1*,...,mD* + *C},* #*VD,* [0*,*1) = *mD.* (3.2.9)

Although Shidlovsky’s original work did not supply an effective procedure to compute the constant *C* out of the rank-*m* first-order linear differential system y *′* = *A*y that has y = (*f₁,...,fm*) t as a solution, such theorems were eventually obtained, firstly by Chudnovsky [Chu80, Corollary 11.3.10] in the Fuchsian case (which is certainly the case we are concerned with, see Remark3.2.12below), and then eventually in the general case by Bertrand, Beukers, Chirskii, and Yebbou, see [BB85] as complemented by [BCY04, § 3]. A far-reaching generalization of Shidlovsky’s lemma is in Bertrand [Ber12, Th´eor`eme 2]. We state only a crude version of Chudnovsky’s result on the Fuchsian case. A brief treatment of this explicit zero estimate is also sketched in Andr´e’s book [And04, § III, Appendix].

Theorem 3.2.10 (Chudnovsky). *Suppose the system* f := *{f₁,...,fm}∈* QJ*x*K *m* ∖ *m* (*x*QJ*x*K) *of* Q(*x*)*-linearly independent formal power series arises as the full com-* *ponent vector of some solution* y = f t *to a Fuchsian first-order linear differential* *system* y *′* = *A*y*, where A ∈ Mm×m*(Q(*x*))*. Let* P *S ⊂* P¹ *be the set of poles in the* *matrix of rational functions A, and define h* :=*s∈Sεs, where εsis the negative* *of the smallest real part of any exponent that occurs in the asymptotic development* *of any one of the functions fi*(*x*) *at the regular singular point x* = *s of the Fuchsian* *ODE.* *Then, for all D ∈* N*>*0*, the mD vanishing filtration jumps of the evaluation* *{*1*,...,m}* *module ED,* [0*,*1) *are contained by the set*

*{*1*,...,m}m{*1*,...,m}*
*VD,* [0*,*1) *⊆* 0*,*1*,*2*,...,mD* + (#*S −* 2) + *mh*; #*VD,* [0*,*1) = *mD.* 2 (3.2.11)

Remark 3.2.12. Thanks to the work on the global nilpotence property by David and Gregory Chudnovsky [CC85a], [DGS94, § VIII], [And89, § VI], [DV01] and the theorem of Honda and Katz [DGS94, § III.6], [And89, § IV.5.3], the holonomic power series in all our (abstract) theorems in this paper are automatically of the Fuchsian class: they have only regular singular points (with rational exponents). Hence Theorem3.2.10applies to them as an explicit Shidlovsky bound. For the proofs of Theorem2.5.1and all its generalizations, this theorem is already sufficient under the supplemental assumption — which is satisfied in all the applications we could conceive of — that the Q(*x*)-linear span of *f₁,...,fm*is closed under the derivation *d/dx*. This remark could also have a significance for the project of refining our qualitative linear independence results to quantitative measures of linear independence.

At the same time, the proof of the Chudnovskys’s theorem (namely: of Galoˇckin’s canceling factorials property and the global nilpotence of an integrable connec- tion that admits at least one *G*-series formal solution with C(*x*)-linearly indepen- dent components) *itself* relies on a suitable qualitative Shidlovsky lemma [DGS94, Prop. VIII.2.3], [CC85a, Theorem 3.1, Lemma 8.3], [And89, § VI.2] in the dual form for simultaneous — that is now *type II Hermite–Pad´e* — functional rational ap- proximants *fi≈ Pi/Q*, 1 *≤ i ≤ m*, selected to have integer coefficients of controlled size as provided by the Thue–Siegel lemma. *△*

All these theorems also embed as very special cases into the broader subject of zero multiplicity estimates for functions satisfying a possibly nonlinear alge- braic differential system. This path was opened up by the groundbreaking works of Nesterenko [Nes88] and Brownawell–Masser [BM80]. We refer to Binyamini [Bin16] for a survey, a modern treatment, and refinements of a large portion of the liter- ature on this rather vast topic; and to [Nes96,NP01] for applications to algebraic independence. In the special context of linear ODEs, the separate streams opened up by Kolchin and Shidlovsky converged in the early 1980s with the resolution of Problem3.2.7, independently by David and Gregory Chudnovsky [CC83] and Osgood [Osg85].

Theorem 3.2.13 (Chudnovsky, Osgood). *Consider an arbitrary set {f₁,...,fm}* *of holonomic functions in* QJ*x*K*. That is, our only assumption now is that each* *of the formal power series fi*(*x*) *separately satisfies some nonzero linear ODE* *Li*(*fi*) = 0*. For an arbitrary ε >* 0*, there exists a constant C*(*ε*) = *C*(*ε*;*L₁,..., Lm*)*,* *effectively computable from the arguments in* [CC83, § 2]*, such that for all D ∈* N*>*0*,* *{*1*,...,m}* *the vanishing filtration jumps of the evaluation module ED* = *ED,* [0*,*1) *satisfy*

*{*1*,...,m} {*1*,...,m}*
*VD,* [0*,*1) *⊆* 0*,*1*,*2*,...,*(*m* + *ε*)*D* + *C*(*ε*)*,* #*VD,* [0*,*1) = *mD.*

In conjunction with Corollary3.1.11, these theorems can be summarized into the following proposition.

Lemma 3.2.14. *Let f₁,...,fm∈* CJ*x*K *be* C(*x*)*-linearly independent* holonomic *power series: there exist nonzero linear differential operators Liover* Q(*x*) *with* *Li*(*fi*) = 0*. Then, for every ε >* 0*, there exists a constant C*(*ε*) *∈* R*, in principle* *effectively computable from the datum* (*ε*;*L₁,..., Lm*) *alone, such that the following* *is true.* *We consider an arbitrary positive integer d ∈* N*>*0*, and write*

Y *d*
x := (*x₁,...,xd*)*, f*i(x) := *fis*(*xs*) *for* i := (*i₁,...,id*) *∈{*1*,...,m}*
*d* *.* *s*=1

*Consider further an arbitrary positive integer D ∈* N*>*0*and, over* i *∈{*1*,...,m}* *d* *,* *an arbitrary set of polynomials*

*Q*i(x) *∈* C[*x₁,...,xd*] *with* deg*x* *j*
*Q*i*< D for all j ∈{*1*,...,d} and* i *∈{*1*,...,m}*
*d* *.*

*Then, in the nonzero formal power series* X *F*(x) := *Q*i(x)*f*i(x) *∈* CJ*x₁,...,xd*K ∖ *{*0*},* i*∈{*1*,...,m}d*

*every lowest-order nonzero monomial term β* x n *in F*(x) *has necessarily an expo-* *nent vector* n = (*n₁,...,nd*)*, all of whose components satisfy*

## nj≤ (m + ε)D + C(ε).

*If moreover the* Q(*x*)*-linear span of f₁,...,fmis closed under the derivation d/dx,* *then ε* = 0 *could be taken.*

Remark 3.2.15. David and Gregory Chudnovsky conjecture [CC83, page 5161] that *ε* = 0 could be taken in Theorem3.2.13, and therefore — as a consequence — also in Lemma3.2.14. However, this conjecture remains unproved even for the case [Wan04] of algebraic functions. *△*

*At this point, for the logic of the proofs, the reader may skip directly ahead* *to § 4. The remainder of § 3collects some examples, placed in their historical* *context, behind the theorems that we borrowed without proof in § 3.2.*

3.3. Some explicit constructions of Hermite–Pad´e approximants. For the rest of § 3, we collect a few simplest and most fundamental illustrating exam- ples, aiming at a modest attempt at sketching the historical seeds of some of the basic ideas in the proofs of the theorems on functional bad approximability that we collected in § 3.2, but also of the broader concept of holonomy bounds and the way we use them in our present paper. A quintessential illustrating exam- ple for the key point in the proofs of Shidlovsky type theorems on functional bad approximability can be taken as the explicit (in the simple case outlined here) determinantal identity (3.3.6) from the theory of the hypergeometric ODE. The number-theoretic relevance of such identities was found by Thue when he created the subject of non-effective Diophantine approximation. Our approach here to Ap´ery limits has perhaps some faint similarity to Thue’s paradigm with its or- ganic ineffectivity; the proofs that we have of the explicit holonomy bounds of Theorem2.5.1do not¹⁷ contain, even in principle, any effective procedure for the far more elusive problem of outputting a set of Q(*x*)-vector space genera- tors for the finite-dimensional holonomic module *H*(*b₁,...,br*; *φ*) attached to a given holomorphic
Q mapping *φ* : (D*,*0) *→* (C*,*0) paired up to a given denomi- *r ′ b₁*+*...*+*br* nators type*i*=1[1*,...,bin*] subject to *|φ* (0)*| > e*. Yet, when favored by the presence of suitable anchors (such as we have in § 10) and levers (such as we have in § 9, § 12.1and § 14.2), the Diophantine repellency principles can occasionally be turned around into true Diophantine inequalities and linear inde- pendence proofs. With Thue’s method, it took over seventy years until a fairly general-scope theory, on a scale comparable to the Gelfond–Baker method of linear forms in logarithms, started to emerge at the hands of Bombieri and his coau- thors [Bom82,BM83,Bom93,BC97a]. But we should probably begin this discussion by delving a bit into our subject’s proper origin: the work of Hermite by which he proved the transcendence of *e*.

17Except in the case b = 0 of integer coefficients. In that very special case, even a much more precise integral finiteness counterpart is contained in the work of Bost and Charles [BC22, § 9.1], in an implicitly effective form.

3.3.1. *Hermite approximations.* The memoir [Her1874] on the exponential func- tion was based on the explicit Hermite–Pad´e approximants to the functions 1, *e*
*x*, *e²* *x* *,...*, *e* *rx* in order to prove the transcendence of *e* by specializing *x* := 1. For *r* = 1 the formula is

*−mx−n* 1 *F₁*; *x − e ·*1*F₁*;*−x* *−m − n −m − n* *x* R₁ *−tx m n* <u>e</u> <u>0</u> <u>e t (t − 1) dt</u> *m*+*n*+1 = *− x* (3.3.2) (*m* + *n*)!

*n−*1<u>m!n!</u>*m*+*n*+1 *m*+*n*+2 = (*−*1) *x* + *O*(*x*) (*m* + *n*)!(*m* + *n* + 1)!

for the unique (up to scalar multiple) combination *B*(*x*) *− e* *x* *A*(*x*) with deg *A ≤* *n,* deg *B ≤ m* that vanishes at *x* = 0 to order at least *m* + *n* + 1. As we can see from the explicit formula, the vanishing order is in fact exactly equal to *m* + *n*+ 1. The existence of such a regular array of formulas further proves that for *any* pair *A*(*x*)*,B*(*x*) of nonzero polynomials of degrees *n* = deg*A* and *m* = deg*B*, the com- bination *B*(*x*)*− e* *x* *A*(*x*) has *x* = 0 vanishing order at most *m* + *n*+ 1, with equality if and only if the form *B*(*x*) *− e* *x* *A*(*x*) is a scalar multiple of (3.3.2). This means that the holonomic function *e* *x* is very badly approximable by rational functions. Hermite’s philosophy, which was later taken up by Siegel who started his 1929 paper [Zan14] in exactly the same way as Hermite [Her1874] — outlining an anal- ogy between numbers, to be approximated in the archimedean absolute value, and functions, to be expanded in power series and approximated in terms of the *x* = 0 vanishing order, — was that the functional formulas could be specialized at alge- braic arguments to yield a full set of small linear forms with integer coefficients in the numbers (the special values) of interest; which in turn can often be used to prove the Q-linear independence of those numbers. The bad approximability prop- erty serves as the sieve for expressing and recognizing a full (linearly independent) set of linear forms, both in the holonomic functions and in their special values, once these are constructed to be reasonably small: as in the functional formula (3.3.2) and its specializations at the algebraic arguments. In Hermite’s method, the func- tional bad approximability of *e* *x* (suitably generalized to include all the powers *x* 2*x rx ×* 1*,e,e,...,e*), *via* identities such as (3.3.2), can be specialized at *x* := *α ∈* Q to derive the Hermite–Lindemann–Weierstrass theorem on the transcendence, and furthermore the bad approximability, of the special value *e* *α*. The content of Shidlovsky’s lemma3.2.8and the Chudnovsky–Osgood theo- rem3.2.13can approximately be described as the statement that a property (only very slightly relaxed) of bad approximability by rational functions is in place for any set of holonomic functions. We illustrate this on the most classical cases of perfect systems.

3.3.3. *The Hermite–Pad´e approximants to* (1 *− x*)
*ν* *.* We have the hypergeometric polynomials identity of Jacobi [Jac1859, § 8] to describe explicitly the Pad´e table for the binomial function (cf. [Zan14, page 75], or Siegel’s introductory paper for

Thue’s Selected Works volume [Thu77, § 2]):

*−ν − n − mνν − m − n* 2 *F₁*; *x −* (1 *− x*) *·*2*F₁*; *x* *−m − n −m − n* *m*+*ν* *n* <u>m+n+1</u>*−ν* + *n* + 1 *m* + 1*m*+*n*+1 = (*−*1) *m*+*n* 2 *F₁*; *x x* (3.3.4) *n* *m* + *n* + 2 *m*+*ν* = (*−*1) *n* <u>m</u> *m* <u>+</u> + <u>n+1</u> *n* *x* *m*+*n*+1 + *O*(*x* *m*+*n*+2 )*,* *n* proved for instance by verifying that all three terms satisfy the second-order Gauss hypergeometric equation with parameters *α* = *−ν − n,β* = *−m,γ* = *−m − n*, and are therefore C-linearly dependent (the argument is also in [Sie37, Hilfssatz 1]). In this identity, the hypergeometric series on the left-hand side (3.3.4) terminate to polynomials of degrees *m* and *n*, and so they give precisely the [*m/n*] Hermite–Pad´e approximant *Bm,n*(*x*) *−*(1 *− x*) *ν* *Am,n*(*x*) to the binomial function (1 *− x*) *ν*, for any *ν ∈* C∖Z. As the *x* *m*+*n*+1 coefficient in the formula (3.3.4) is nonzero, we see here another explicit example of a bad approximability by rational functions. Now with *ν ∈* Q, a standard game of Diophantine approximation, both in inef- fective (the original and simplest proof of Thue’s theorem for the special case of *r*-th roots from rational numbers) and, in favorable rare circumstances, effective works (Thue, Siegel, Baker, and Gregory Chudnovsky [Chu83b]), is to take the diagonal [*n/n*] of the Pad´e table, specialize *x* to some rational number *ξ ∈* (0*,*1) *∩* Q, and exploit the ensuing small linear forms whose generating function

|∞|||ν||
|---|---|---|---|---|
|n=0|n,n||n,n||
|∞||||n|
|n=0|2||||
|∞|n|2n 2n||2n 2n|
|n=0|1+ 21−ξ √|n 1± 21−ξ √ −2|−2|n 1− 21−ξ √|

X *B* (*ξ*) *−* (1 *− ξ*) *A* (*ξ*) *z* *n*

X *−ν − n − n ν − n − n* = *F₁*; *ξ −* (1 *− ξ*) *ν* 2 *F₁*; *ξ z* (3.3.5) *−*2*n −*2*n*

M <u>z</u> M*∞*<u>z</u>*n* *∈* Z + (1 *− ξ*) *ν* Z (den(*ν*)den(*ξ*)) *n*=0 (den(*ν*)den(*ξ*))

is holonomic on C ∖ and overconvergent at the smaller of these *−*2 singularities; so the convergence disc of (3.3.5) is *|z| <*, the distance to the next singularity. Baker [Bak64] famously used the *{*2*,*3*, ∞}*-adic properties of *√* (3.3.5) with the choice *ν* := *−*1*/*3 and *√* *ξ* := 3*/*128 — so (1 *− ξ*) *ν* = (8*/*5) 3 2, and the 3-adic convergence radius is 1 *√* */* 3, thanks to *|ξ|*3= *|*3*/*128*|*3= 1*/*3, rather than the “generic” 1 *√* */*3 3, — to derive the explicit sub-Liouville in- equality *|* 3 2 *− p/q| >* 10 *−*6 *q* *−*2*.*995. (Baker’s analysis is synthesized by [Chu83b, Theorem 3.5], following which Chudnovsky sets forth to compute the exact de- nominators asymptotic to refine the crude 4 *n* from 2 *nn*, and thus improve Baker’s effective irrationality measure to 2*.*43; see also [ p Chu79].) For the general cubic (or higher) root *r* *a/b*, this analysis stands no chance for a sub-Liouville effective irrationality measure (unless *b* is much bigger than *a*). But Thue [Thu77, § 9], in his groundbreaking paper *Bemerkungen ¨uber gewisse* *N¨aherungsbr¨uche algebraischer Zahlen* written in 1907, proved the ineffective irra- tionality measure 1 +*r/*2 +*ϵ* by — in effect — observing that one excellent rational

p *r ×* approximant *p/q ≈ a/b ∈* Q *∩* (0*,*1) yields the infinite set of fair rational ap- proximants r <u>pBn,n(1 − aq</u> *r* <u>/bp</u> *r* <u>) a</u>

|qA the gap principle — the existence of a second excellent r /bp Hilfssatz 2], or [AR80, Lemma 2] for an axiomatization)|r ≈ r r (1 − aq /bp) n,n and that these form a fairly dense net of fair approximants, thus precluding — by|
|---|---|
|n +1)|(x) B (x) = (− ,n +1 n,n with the nonvanishing determinant proving at once the requisite non-equality r r /bp) pB (1 − aq n,n|
|̸ =) ν − x)) (1 k n 1)|r r qA (1 − aq /bp) n,n α ∈ Q (other than ities), where Thue could not rely on the explicit Hermite–Pad´e approximants to, to derive the existence of similar (but vaguer) polynomial identities. His key discovery was that the inexplicit polynomial identities found nonconstruc- way as in the explicit special case of (3.3.4) and (3.3.6). In particular, Thue used a Wronskian determinant to replace the explicit determinant (3.3.6), now evaluating +1 polynomial of the form η > 0. As deg V x = 1 construction after taking the corresponding derivative of his auxiliary polynomials. (See also Zannier [Zan09, § 2] or Masser [Mas16, § 12] for a detailed treatment and Shidlovsky’s lemma is a different generalization of Thue’s Wronskian argument, whose proofs can still roughly be summarized by a (higher rank) determinantal identity akin to (3.3.6) (of which the latter is strictly speaking a particular and representative case) remaining “almost in the monomial form.” rems3.2.8and3.2.10, and their multiple variations such as [Bom81, § 3] from the Prop. VIII.2.3], [CC85a, Theorem 3.1, Lemma 8.3] from the proof of the Chud- novskys’s fundamental theorem that we mentioned in Remark3.2.12. log(1 − x also Feldman–Nesterenko [PS98, ch. 2, § 3.2], Jager [Jag64], and Chu [Chu05] for k − x) + log(1 − x) 2 n +1 x|

*,* *b*

p *p* *′* */q* *′* *≈* *r* *a/b*. For that Thue used the *x* := 1*− aq* *r* specialization in the polynomial identity (cf. [Sie37,

*n−*1<u>(n!)</u> 2 2*n*+1 *An,n*(*x*)*Bn*+1*,n*+1(*x*) *− A* 1) *x,* (2*n*)!(2*n* + 1)! (3.3.6)

<u>pBn+1,n+1(1 − aq</u> *r* <u>/bp</u> *r* *r r*
*,* for all *n* = 0*,*1*,*2*,....*
*qAn*+1*,n*+1(1 *− aq /bp*

For arbitrary algebraic targets *r*-th roots or cubic irrational-

the binomial functions (1, he instead employed [Thu77, § 11] the Dirichlet box principle, in a flash of insight in the 1908 paper *Om en generel i store hele tal* *uløsbar ligning*

tively by the Dirichlet box principle worked, *grosso modo*, in essentially the same

to some nonzero degree-2*n x* (2*−η*)*n* *V* (*x*), with small coef- ficients, for a suitably small parameter *V ≤ ηn*+1 — or alternatively, as Thue argued, since the coefficients of are small, — the polynomial *V* (*x*) has forcibly a low order of vanishing at the point *− aq* *r* */bp* *r*. Then Thue runs the

## a discussion of nuances.)

It includes Theo-

proof of Bombieri’s *G*-functions theorem that we discuss in § 15.1, and [DGS94,

3.3.7. *The Hermite–Pad´e approximants to*)*.* We have [Jac1859, § 8] (see various generalizations) X *n*
*n* 2X*n* *n* 2 2 (*Hn−k− H* (1 *− x*) *k* *k k* *k*=0 *k*=0 (3.3.8) Z1

|2n+1|1 n||
|---|---|---|
||0|2n n|

*n* <u>t (t −</u>2*n*+2 = *x* *n*+1 *dt* = *−* + *O*(*x*)*,* (*tx −* 1) (2*n* + 1)

P*r* where *Hr*:=*k*=11*/k* are the harmonic numbers.

Remark 3.3.9. In terms of the general Meijer *G* function Z Q*m*Q*n*

|a ··· a|j=1|j s|
|---|---|---|
|b ··· b|p j j=n+1 2|j n+1 n+1 2,,0 2 0 0|

*m,n* 1 *p* <u>j=1</u> <u>Γ(bj− s) Γ(1 − a + s) ds</u> *Gp,q* 1 *q* *z* = Q*q*Q *z,* *ℜ*(*s*)=*σ j*=*m*+1Γ(1 *− b* + *s*) Γ(*a − s*) 2*πi*

the remainder term in (3.3.8) can be expressed also as *−*(*n*!) *G²* 1 *− x*. This general definition as a Barnes integral is valid under the assumption that all poles of all Γ(*bj− s*) are on the right of the integration line *ℜ*(*s*) = *σ*, while all poles of all Γ(1 *− aj*+ *s*) are on the left of that line. *△*

Here,

X *n* *n* 2 *−n − n* <u>2 − x</u> (1 *− x*) *k* = *F*; 1 *− x* = *x* *n* *P,* 2 1 *n* *k* 1 *x* *k*=0(3.3.10) *n* <u>1 d</u>2 *n* *Pn*(*x*) := *n* (*x −* 1) 2 *n*! *dx*

in terms of the Legendre polynomials *Pn*(*x*): the complete orthogonal system on [*−*1*,*1] under the Lebesgue measure and the normalization *Pn*(1) = 1. Their gen- erating series X *∞* <u>1</u>*n* *√* = *Pn*(*x*)*z* (3.3.11) 1 *−* 2*xz* + *z²* *n*=0 is precisely the function whose integrality properties — namely: that *Pn*is integer- valued on the odd integers, amounting to the Z[*x*] polynomials (2*x*) *n* *Pn*(1*/x*) in § 3.3.13 below — we exploit in § 14. If like in § 3.3.3we multiply (3.3.8) by *z* *n* and sum the generating series over *n ∈* N, the resulting Q[*x*]J*z*K + log(1 *− x*) Z[*x*]J*z*K

function is holonomic in *z* and has its Z[*x*]J*z*K and Q[*x*]J*z*K components satisfy the homogeneous and inhomogeneous first-order ODEs

(*−*1 + 4*z −* 2*xz − x²z²*)*Y* *′*

(*z*) + (2 *− x − x²z*)*Y* (*z*) = 0
and (3.3.12)

(*−*1 + 4*z −* 2*xz − x²z²*)*Y* *′*

(*z*) + (2 *− x − x²z*)*Y* (*z*) = *−x,*
respectively. These are holonomic functions on *√*2 <u>1 ± 1 − x</u> C ∖ *{p−*(*x*)*,p*+(*x*)*}, p±*(*x*) :=*,* *x*

where these singularities can be also directly obtained from (3.3.10) and (3.3.11). Specializing *x* = 1*/n* and *y* = 1*/m*, we have

## p−(1/n)p+(1/m)/|mn| = 1 + o|m/n|→1(1).

This asymptotic is related to the analyticity mechanism with Hadamard products in § 14.1, and could be also used there as an alternative, but ultimately equivalent given § 3.3.13just below, proof of TheoremC.

||THE LINEAR INDEPENDENCE OF 1,||ζ(2), AND|L(2,χ|
|---|---|---|---|---|
||||1 −x x||
||||1+||
|n|2||||
|k=0|n−k 2 2n+1|k 1|2n+1||
|||0||2n n|

*−*3) 59

3.3.13. *The Hermite–Pad´e approximants to* log*.* The change of variables *x 7→* 2*x/*(1 + *x*) in (3.3.8) rewrites the formula thus: X *n* <u>1 − x</u> 2 (*H − H*) (1 *− x*)
*k* (1 + *x*) *n−k* + log (2*x*) *n* *Pn*(1*/x*) *k* 1 + *x* Z *n n* <u>t (t − 1) x</u>2*n*+2 = (*x* + *x*) *n*+1 *dt* = *−* + *O*(*x*)*.* (2*tx −* 1 *− x*) (2*n* + 1)

In § 14we use the generating functions of these formulas specialized to *x* := 1*/a* with *a* a large odd integer.

4. Concentration of measure
If we randomly and independently sample a very large number *n −*1 of uniformly distributed points of the segment [0*,*1], the *n* spacings that remain will be almost surely close to some ordering of the set *{*log(*n/j*)*/n* : 1 *≤ j ≤ n}*, while the *n −* 1 sample points themselves will be almost surely close to some ordering of the set *{j/n* : 1 *≤ j < n}*. These facts are simplest expressions of the Law of Large Numbers in statistics, with the precise quantitative decay rates being captured by the *concentration of measure phenomenon* of Dvoretzky and Milman [MS86,Mil92, Led01] for the high-dimensional *ℓ* *r* -ball, in the respective cases *r* = 1 and *r* = *∞*. A popular expression of the measure concentration principle, due to Gromov [Gro07, § 3 2 <u>1</u>

*.*20], is to say that the *observable diameter* of the unit volume *ℓ*
*r* -ball in the asymptotic of high dimension *n* is on the order of only<s>√</s> <u>1</u> *n* = *o*(1), in contrast to *√* its diameter as a metric space which is on the order of *n*. It is the observable and not the metric properties that are relevant to the various auxiliary polynomial constructions undertaken in Diophantine approximation. These specific distributions (and the finer statistics) are best expressed by the fact [BGMN05, Theorem 1] (going back¹⁸ to Emile Borel [ ´ Bor1914, § V] for the *r* = 2 case of the Euclidean ball; see also [SZ90, Lemma 1] or [RR91, § 3]) that the normalized volume measure of the *n*-dimensional *ℓ* *r* ball is generated stochastically by the random vector ! <u>X₁ Xn</u> *r r* 1*/r* *,...,* *r r* 1*/r* *,*
(*|X₁|* +*...* + *|Xn|* + *Z*) (*|X₁|* +*...* + *|Xn|* + *Z*)

where *X₁,...,Xn*are independent and identically distributed random variables <u>1</u> *−|t|r* with probability density function 2Γ(1+1*/r*) *e*, and *Z* is a jointly independent random variable with the exponential density function *e* *−t* *· χ*[0*,∞*)(*t*). Moreover, the concentration function is Gaussian. These features are general, while for our purposes here, only the simplest statement with the *ℓ* *∞* -ball is used. In this *r →∞* limiting case, one additional (but only technical) simplification is that the random vector components in the stochastic generation of *µ*[*−*1*,*1]*n* are independent rather than merely asymptotically independent. In the multivariable auxiliary Diophantine constructions §§ 6and8, we will use measure concentration ideas as described in § 2.13.4. One aspect of this is

18The classic theorem relating the normal distribution to the Euclidean sphere is popularly ascribed to Poincar´e in 1912, but see [DF87, § 6] for a scrupulous historical research, and a

|ascribed|to Poincar´e|in 1912,|but see [DF87,|§ 6] for|a scrupulous|and a|
|---|---|---|---|---|---|---|
|discussion of a broader context.|||||||

to constrict the component sets *{kj}* of the high-dimensional exponent vectors k in all the monomials x k occurring in the auxiliary polynomial constructions from the evaluation modules that we introduced in § 2.13.1and studied in § 3.1. This type of application is among the most standard in Diophantine approximation, after the classic works of Roth [BG06, § 6.3.5] and Schmidt¹⁹ [BG06, § 7.5.15], and especially Wirsing [Wir71, § 4.2] (see also [Sto74, Theorem 7.2.1] for two alternative and more detailed treatments of the relevant material from Wirsing’s argument). Methodologically our high-dimensional Diophantine analysis in § 6is rather similar to the multivariable auxiliary polynomial constructions that Wirsing used in the proof of his theorem on the bad approximability of a fixed algebraic target by algebraic approximants of a given degree.

4.1. The Erd¨os–Tur´an bound. Recall the definition of the box discrepancy func- tion on the hypercube; cf [CDT21, § 2.5.3]. Definition 4.1.1. The (normalized, box) discrepancy function *D* : [0*,*1]
*n* *→* (0*,*1] is the supremum over all closed intervals *I* = [*a,b*] *⊂* [0*,*1] of the defect between the length *µ*Lebesgue(*I*) = *b − a* of *I* and the proportion of points falling inside *I*: <u>1</u> *D*(*t₁,...,tn*) := sup *µ*Lebesgue(*I*) *−* #*{i* : *ti∈ I}.* *I⊂*[0*,*1)*n*

*n ≃ n* With the identification [0*,*1) *−→* T induced from *e*(*t*) := exp(2*πit*), harmonic analysis on the circle supplies a basic way to upper-bound the discrepancy function. The Erd¨os–Tur´an inequality states [DT97, Theorem 1.14]

X *K* ! <u>1 1 e(kt₁) +... + e(ktn)</u> *D*(*t₁,...,tn*) *≤* 3 + *∀K ∈* N*,* (4.1.2) *K* + 1 *k n* *k*=1 in terms of the character sums on the group T.

4.2. The large deviations bound. The following estimate will be critical. Theorem 4.2.1. *There exist two absolute constants C,c ∈* R *such that for any* *ε >* 0 *and any n ∈* N*, the set*
*Bεn*:= *{*t *∈* [0*,*1] *n* : *D*(t) *≥ ε}* *−cε⁴n* *has n-dimensional Lebesgue measure smaller than Ce.*

For instance, the proof will show that we can take *c* = 1*/*300 and *C* = 100 in this theorem.

19In the proof of Schmidt’s Subspace theorem, the “ *d* + 1” exponent for the bad approxima- bility in projective space P*d*receives a probabilistic explanation as the reciprocal of the equal expectations of the individual coordinates of a point *ξ* taken at random from the surface bound- ary of the *d*+1-dimensional standard simplex. The concentration property, used for the parameter count at the auxiliary polynomial construction in the Thue–Siegel lemma, states precisely that all the column sums in a tall *n ×* (*d* + 1) matrix made of *n →∞* such independent and identically distributed random rows *ξ* converge in probability to the expectation *n/*(*d*+ 1), at an asymptotic rate exponential in *−n*. See [FW94, § 3, *Example 1*] for a broader context of Harder–Narasimhan filtrations on graded algebras of auxiliary functions. The work of Faltings and W¨ustholz made a deeper use of probability measures which, in combination with the Faltings product theorem for directly treating the nonvanishing of the auxiliary construction at the special point, ultimately eliminates the difficult geometry of numbers part from Schmidt’s proof.

Remark 4.2.2. The existence of an exponential (in the negative of the dimension) asymptotic decay rate is a hallmark of basic concepts of entropy in the theory of large deviations [Ell06]. The specific rate estimate worked out in Theorem4.2.1is of no consequence for our purposes, but its existence is used crucially in §§ 6,8. An al- ternative path to Theorem4.2.1, not using harmonic analysis and the Erd¨os–Tur´an bound (and with different, indeed better numerical constants *c,C*), but instead taking for base the rudimentary Chebyshev estimate [Wir71, Lemma 12], can be *−πr²* derived from the bound *≤ e* on the concentration function [Led01, Prop. 2.8] for the uniform measure on [0*,*1] *n*. In Ledoux’s book, the latter concentration inequal- ity is obtained as a consequence [Led01, Cor. 2.6] under a contraction of the sharp *−r²/*2 estimate *≤ e* for the concentration function of the canonical Gaussian measure on R *n*. The latter, in turn, is traditionally a consequence of L´evy’s isoperimetric inequality on the Euclidean sphere [Led01, Theorem 2.3]. *△*

Our proof of Theorem4.2.1will be based on the most standard form of Hoeffd- ing’s concentration inequality [Hoe63]. For the sum of independent random vari- ables *X₁,...,Xn*taking values in the interval [*−*1*,*1], Hoeffding’s inequality [BLM13, Theorem 2.8] bounds the large deviation tail probability exponentially by

*−ε²n/*2
P *X₁* +*...* + *Xn−* E[*X₁* +*...* + *Xn*] *≥ εn ≤* 2*e.* (4.2.3)

On changing *ε* to *ε/*2 and using the triangle inequality and the subadditivity of probability, we can apply this to the real and imaginary parts of T-valued indepen- dent random variables *Z₁,...,Zn*to get the following variant:

Lemma 4.2.4 (Hoeffding). *The sum of independent random variables Z₁,...,Zn* *taking values in the complex unit circle* T *has the tail probability large deviations* *bound* *−ε²n/*8
P *Z₁* +*...* + *Zn−* E[*Z₁* +*...* + *Zn*] *≥ εn ≤* 4*e.* (4.2.5)

*Proof of Theorem4.2.1.* In combination with the Erd¨os–Tur´an bound, we derive a proof of the theorem, with the following explicit estimate. Take *Z₁,...,Zn*to be independent and uniformly distributed points of the circle T. Then E[*Z₁* *k* +*...* + *Zn* *k*] = 0 for all *k* = 1*,*2*,...*, giving uniformly by Hoeffding’s bound (4.2.5)

<u>1 Z₁</u> *k* <u>+... + Zn</u> *k* *−ε* 2 *k* 2 *n/*8 P *≥ ε ≤* 4*e.* (4.2.6) *k n*

It follows that for every *K ∈* N and *ε >* 0 the probability

X 1 *K k k* ! 3 *Z₁* +*...* + *Zn*3*−ε*2*n/*8 P + 3 *≥* + 3*Kε ≤* 4*Ke.* *K* + 1 *k n K* + 1 *k*=1

If we firstly change *ε* to (*ε/*6) 2 and then select *K* := *⌊*6*/ε⌋*, we derive ( *K* !) <u>3</u> X <u>1 Z₁</u> *k* <u>+... + Zn</u> *k* *−ε* 4 *n/*288 inf P + 3 *≥ ε ≤* min 1*,*(24*/ε*)*e.* *K∈*N *K* + 1 *k n* *k*=1 (4.2.7) By the Erd¨os–Tur´an inequality (4.1.2), the left-hand side of (4.2.7) is an upper bound on our requisite vol(*Bεn*) = vol(*{D*(t) *≥ ε}*). The right-hand side of (4.2.7) *−ε⁴n/*300 is majorized by 100*e* for all *n ≥* 1 and all *ε >* 0. □

5. The cost of an integration
The basic idea of our solution [CDT21] of the unbounded denominators con- jecture is that we can get useful holonomy bounds on certain Q(*x*)-linear spaces of algebraic functions that come from a supposed ZJ*q*K modular function *f* (*τ*) on a noncongruence subgroup of SL₂(Z), expanded formally in the modular function *x* = *λ/*16 via the equality of rings ZJ*q*K = ZJ*x*K. In that setting, the key point was in getting an asymptotically tight holonomy bound which only runs into a contradiction upon successively including more and more functions with the trans- formation *f* (*τ*) ⇝ *f* (*pτ*) for a range of primes *p*, and finding that the increase in the dimension of ZJ*q*K modular functions is more than the increase in the holonomy bound, unless *f* (*τ*) was congruence to begin with. In our present paper, we have a somewhat analogous scheme where the role of R the transformation *f* (*τ*) ⇝ *f* (*pτ*) is taken up by an integration *f* (*x*) ⇝ (*f* (*x*) *−* *f*(0)) <u>dx</u> *x*. Here it is more of a gamble whether or not the increase in the dimension (which we compute in § 12and § 14.3for our main application to TheoremsAandC) turns out enough of a compensation for the increase in the bound (which comes entirely through the added denominators, and is handled in the present section by a prime number theorem estimate). We find it astonishing that the integrations gamble succeeds as a crucial ingredient for both of our main applications in the present paper: TheoremAon the Q-linear independence of 1*,ζ*(2), and *L*(2*,χ−*3), and TheoremCon the irrationality of certain products of two logarithms. This section establishes some preparatory Lemmas which will be used to com- pute the added denominator cost for including such integrations into the setup of Theorem2.5.1. The upshot will be the integration cost function of Definition6.0.1 of the next section, and our main result Theorem6.0.2where this function is used to define an added denominators term *τ* *♯* to the *τ*(b) of Theorem2.5.1. The following lemma is a direct consequence of the prime number theorem.

Lemma 5.0.1.

*(1)If k ∼ γn for a fixed γ ∈* (0*,*1]*, the lowest common multiple Ln,kof the* *consecutive integers n − k,n − k* + 1*,...,n is asymptotic under n →∞ to*
   *⌊*1*/γ* X *⌋−*1 <u>1</u>  <u>n</u> exp  *k* + + *o*(*n*)*.* *h ⌊*1*/γ⌋* *h*=1

*This bound is uniform for all γ ≥ γ₀, where γ₀ >* 0 *is a fixed constant, in* *the following sense, for any ϵ >* 0*, there exists N* = *N* (*γ₀,ϵ*) *such that for* *all n ≥ N and γ ≥ γ₀, the error term is at most ϵn.*

*(2)If k* = *o*(*n*)*, then the lowest common multiple Ln,kof the consecutive inte-* *gers n − k,n − k* + 1*,...,n is* exp(*o*(*n*))*. Moreover, as n →∞, we have for* *all* 0 *≤ k ≤ n,*
   *⌊*1*/γ* X *⌋−*1 <u>1</u>  <u>n</u> *Ln,k≤* exp  *k* + + *o*(*n*)*,* *h ⌊*1*/γ⌋* *h*=1

*where γ* = *k/n and and if k* = 0*,γ* = 0*, the above formula is to be inter-* *preted as* exp(*o*(*n*))*. The error term o*(*n*) *in this upper bound is uniform.*

Basic Remark 5.0.2. If *k ≥ n/*2, then [1*,*2*,...,n*] = [(*n − k*)*,...,n*], because
if *p ≤ n* then some multiple of *p* lies in [*n/*2*,n*]. Hence *Ln,k*does not depend on *k*

within this range. With *γ* = *k/n* and *n →∞*, the exponent in this inequality in terms of *γ* as a multiple of *n* is given in Figure5.0.3. *△*

Figure 5.0.3. The bound for log(*Ln,k*)*/n* as a function of *γ* = *k/n*

with *n →∞*.

*Proof of Lemma5.0.1.* We begin with part (1). By the prime number theorem, the P main term in [1*,...,n*] (after taking log) is given by*p≤n*log*p* (i.e., we may just count primes without counting multiplicities). The error term here is independent of *γ*. Thus the exponential asymptotic rate of [*n − k,...,n*] is given by counting how many of the primes *p ≤ n* divide at least one among *n − k,...,n*. The only primes *p ≤ n* not occurring in this count are those that admit an *a ∈* N*>*0such that *ap < n − k* and (*a*+ 1)*p > n*. Given such an *a*, the primes *p* in question are exactly the primes from the interval (*n/*(*a*+ 1)*,* (*n − k*)*/a*). This is a non-empty interval if and only if *a* + 1 *<* 1*/γ*; in which case its length equals *n*((1 *− γ*)*/a −* 1*/*(*a* + 1)). Hence, log [*n − k,...,n*] amounts to   *⌊*1*/γ* X *⌋−*1 *n*1 *−* ((1 *− γ*)*/a −* 1*/*(*a* + 1)) + *o*(*n*) *a*=1     *⌊*1*/γ* X *⌋−*1 = *n* *γ*  1*/a* + 1*/*(*⌊*1*/γ⌋*) + *o*(*n*)*.* *a*=1

Note that from our assumption *γ ≥ γ₀*, the above sum is a finite sum with a uniform upper bound on its number of terms. Also, the error term from the prime number theorem is uniformly controlled as it is only being applied to intervals whose lengths and endpoints are controlled uniformly in *n*. We now consider case (2) of Lemma5.0.1. The precise formulation of the first assertion is that for any *ϵ >* 0, there exist *N* = *N* (*ϵ*) and *δ* = *δ*(*ϵ*) such that for all *n > N* and all *k < δn*, we have *Ln,k< ϵn*. This is a consequence of (1). More precisely, for *δ <* 1*/*2 by definition, for all *k < δn*, we have    *⌊*1 X */δ⌋−*1 <u>1</u>  <u>n</u> *Ln,k≤ Ln,δn*= exp  *δn* + + *oδ*(*n*) *h ⌊*1*/δ⌋.* *h*=1

*≤* exp *δ*(1 + log(1*/δ*)) + (1*/δ −* 1) *−* *n* + *oδ*(*n*)

Note that lim*δ→*0*δ*(1 + log(1*/δ*)) + (1*/δ −* 1) *−*1 = 0; we pick a *δ* = *δ*(*ϵ*) with *δ*(1 + log(1*/δ*)) + (1*/δ −* 1) *−*1 *< ϵ/*2. For this *δ*, by (1), there exists *N* = *N* (*δ,ϵ*) = *N* (*ϵ*) such that for *n > N*, the error term *oδ*(*n*) *<* (*ϵ/*2)*n*. Then for all *n > N* and *k < δn*, we have *Ln,k< ϵn*. The precise formulation of the second assertion is that for any *ϵ >* 0, there exists *N* = *N* (*ϵ*) such that for all *n > N* and all 0 *≤ k ≤ n*, we have   *⌊*1*/γ* X *⌋−*1  <u>1</u>  <u>n</u> log*Ln,k≤ k* + + *ϵn.* *h ⌊*1*/γ⌋* *h*=1

Note that from the proof of the first assertion above, there exists *δ* = *δ*(*ϵ*) such that the above inequality holds for all *n > N₁*(*ϵ*) and *k < δn*. Moreover, from part

(1) with *γ₀* = *δ*, the above inequality holds for all *n > N₂*(*δ,ϵ*) = *N₂*(*ϵ*). Thus the desired bound holds for all *n >* max*{N₁*(*ϵ*)*,N₂*(*ϵ*)*}*. □ The following is a variant of the above lemma.
## Lemma 5.0.4.

*(1)Fix γ₀ ≤ γ₀*
*′* *∈* (0*,*1)*. For k,l ≤ n such that γ₀ ≤ k/n and γ₀ ≤ l/n ≤ γ₀* *′* *,* *the logarithm of the product L* *≥* *n,k* *l* *of the primes p > l that have some multiple* *in the interval* [*n − k,n*] *is asymptotic — as n →∞ uniformly with respect* *to k,l — to*   *⌊*(*n−k*) X */*max(*k,l*)*⌋* + *k* 1*/h* + <u>n</u> *− l* + *o*(*n*)*,* *⌊*(*n* + (*l − k*)+)*/*max(*k,l*)*⌋* *h*=1

+ P*b* *where α* := max(0*,α*) *and the convention being thath*=*ais over all* *integers in the range a ≤ h ≤ b, and the empty sum is zero.*

*(2)Moreover, as n →∞, for all* 0 *≤ k,l ≤ n, we have*   *⌊*(*n−k*)
X */*max(*k,l*)*⌋* + *≥l*  + <u>n</u> log*L* *n,k* *≤ k* 1*/h* + *− l* + *o*(*n*)*,* *⌊*(*n* + (*l − k*))*/*max(*k,l*)*⌋* *h*=1

*where the error term is uniform with respect to all k,l.* *(If k* = *l* = 0*, the right-hand side of the above bound is to be interpreted* *as o*(*n*)*.)*

*Proof.* We begin with part (1). As in the proof of Lemma5.0.1, the primes *p ≤* *n* that do not have any multiples among *n − k,...,n* are the ones that lie in *⌊n/k⌋−*1 *∪a*=1(*n/*(*a* + 1)*,* (*n − k*)*/a*). The new assumption here that *p > l* implies that *a <* (*n − k*)*/l*, and hence that

*⌊*(*n−k*)*/k⌋* *∪a*=1(*n/*(*a* + 1)*,* (*n − k*)*/a*) *∩* (*l,n*]

= *∪* *h* *a*=1 0 *−*1 (*n/*(*a* + 1)*,* (*n − k*)*/a*) *∪* (max(*n/*(*h₀* + 1)*,l*)*,* (*n − k*)*/h₀*)*,*

## where h₀ = ⌊(n − k)/max(k,l)⌋.

By the prime number theorem, our asymptotic is given by

X *h* 0 !

+ *o*(*n*)

|n − l −|((n − k)/a − n/(a + 1)) − (max(n/(h₀ + 1),l) − n/(h₀ + 1))||
|---|---|---|
||a=1||
|h||h|
|a=1||a=1|

X0X0 !!

= *k* 1*/a* + max(*n/*(*h₀* + 1)*,l*) *− l* + *o*(*n*) = *k* 1*/a* + (*n/*(*h₀* + 1) *− l*) + + *o*(*n*)

<u>n n</u> and *n/*(*h₀* + 1) = = +. *⌊*(*n − k*)*/*max(*k,l*)*⌋* + 1 *⌊*(*n* + (*l − k*))*/*max(*k,l*)*⌋* The precise formulation of the second assertion (2) is that for any *ϵ >* 0, there exists *N* = *N* (*ϵ*) such that for all *n > N* and all 0 *≤ k,l ≤ n*, we have   *⌊*(*n−k*) X */*max(*k,l*)*⌋* + *≥l*  + <u>n</u> log*L* *n,k* *≤ k* 1*/h* + *− l* + *ϵn.* *⌊*(*n* + (*l − k*))*/*max(*k,l*)*⌋* *h*=1

By Lemma5.0.1(2), there exists *δ* = *δ*(*ϵ*) such that for all *n > N₁*(*ϵ*) and all *k ≤ δn*, we have

log*L* *≥* *n,k* *l* *≤* log*Ln,k< ϵn.*

Therefore, we now assume *k > δn*. For *l <* min*{δ,ϵ/*2*}n < k*, by Lemma5.0.1(1), we have that for *n > N₂*(*δ,ϵ/*2) = *N₂*(*ϵ*),   *⌊*(*n* X *−k*)*/k⌋* *≥l*  + <u>n</u> log*L* *n,k* *≤* log*Ln,k≤ k* 1*/h* + (*ϵ/*2)*n* *⌊n/k⌋* *h*=1   *⌊*(*n* X *−k*)*/k⌋* +   + <u>n</u> *≤ k* 1*/h − l* + *ϵn,* *⌊n/k⌋* *h*=1

which is the desired bound as max(*k,l*) = *k* in this case. For *l >* (1 *− δ/*2)*n*, by *≥l ≥*(1*−δ/*2)*n ′* definition, we have log*L* *n,k* *≤* log*L* *n,k*. Applying (1) to *γ₀* = *δ,γ₀* = 1 *− δ/*2, we have that there exists *N₃* = *N₃*(*δ*) = *N₃*(*ϵ*) such that for all *n > N₃*, we have   *⌊*(*n−k*)*/*max( X *k,*(1*−δ/*2)*n*)*⌋* *≥*(1*−δ/*2)*n*   log*L* *n,k* *≤ k* 1*/h* *h*=1 + <u>n</u> + + *−* (1 *− δ/*2)*n* + (*ϵ/*2)*n.* *⌊*(*n* + ((1 *− δ/*2)*n − k*))*/*max(*k,* (1 *− δ/*2)*n*)*⌋*

Note that the first term is 0 since *n − k <* (1 *− δ/*2)*n* and the second term *≤* *n −* ((1 *− δ/*2)*n ≤* (*δ/*2)*n*. For the above proof, we may shrink *δ* to make it *< ϵ* and then the above discussion shows that for all *l ≥* (1 *− δ/*2)*n*, we have the desired bound

log*L* *≥* *n,k* *l* *≤* log*Ln,k≤ ϵn.*

Now we only remain to consider *k ≥ δn* and min*{δ,ϵ/*2*}n ≤ l <* (1 *− δ/*2)*n* and this case follows from (1). □

6. The fine holonomy bound
In this section, we arrive at our first main holonomy bound (Theorem6.0.2), which we prove by revisiting the method in [CDT21, § 2.5] and enhancing it by the (standard) results of § 3and § 4. This elementary treatment of our bound suffices for the proof of TheoremsAandCand for all our other applications in this paper. Later, in § 7and § 8, we will prove other holonomy bounds, some of which involve a Bost–Charles double integral that is theoretically smaller than the rearrangement integral in (6.0.15); however, we will find in Remark8.1.17and § 8.3the difference to be negligibly small in practice. For our default treatment we have opted to highlight the increasing rearrangement feature which occurs, under a probabilistic interpretation, simultaneously in the top and bottom quantities in the holonomy quotient (6.0.10). In order to state our holonomy bound, we first define (following Lemma5.0.4) a function to measure up the additional contributions to the coefficient denominators in our multivariable evaluation module under including the *integrals* of our original set of functions, as discussed in § 5. (In the statement of Theorem6.0.2, these will be the functions *fi*of the form (6.0.9) with *ei>* 0.)

Definition 6.0.1. For 0 *≤* max*{u,*1*}≤ v* and *w ≤ v*, set   Z1Z*v* *⌊*(*t−*1)*/* X max(1*,w*)*⌋* *I* *u* *v*

(*w*) := max*{t − w,*0*} dt* + 1*/h dt* min*{u,*1*}* max*{u,*1*}**h*=1 Z*v*
<u>t</u> + max *− w,*0 *dt.* max*{u,*1*}⌊*(*t* + max(0*,w −* 1))*/*max(1*,w*)*⌋*

## We now have:

Theorem 6.0.2. *Consider two positive integers m,r ∈* N*>*0*, a nonnegative integer* *vector* e := (*e₁,...,em*) *∈* N *m* *, and an m × r rectangular array of nonnegative real* *numbers* b := *bi,j* 1*≤i≤m,*1*≤j≤r* *,*

*all of whose columns have the form*

0 = *b₁,j*= *···* = *buj,j< buj*+1*,j*= *···* = *bm,j*=: *bj, ∀j* = 1*,...,r,* (6.0.3)

*for some uj∈{*0*,*1*,...,m} depending on the column. Let*

*σi*:= *bi,*1+*...* + *bi,r, i* = 1*,...,m*

*be the i-th row sum, and define*

X *m*X*r* *♭*<u>1 1</u>2 *τ* (b) := 2 (2*i −* 1)*σi*= *σm−* 2 *ujbj∈* [0*,σm*]*.* (6.0.4) *m* *i*=1 *m* *j*=1

*and, with Iξm*(*ξ*) *as in Definition6.0.1,* ( *m* ) X *τ* *♯*

(e) := (2*/m²*) min *ξ ei*+ max *eiIξm*(*ξ*)*.* (6.0.5)
*ξ∈*[0*,m*] *i*=1 1*≤i≤m*

*Define, finally,* *τ*(b; e) := *τ* *♭*

(b) + *τ* *♯*
(e)*.* (6.0.6)

*Consider a sequence of holomorphic mappings φ₀,...,φl*: (D*,*0) *→* (C*,*0) *with* *derivatives (* conformal sizes*) satisfying*

*|φ* *′* 0

(0)*| < |φ* *′* 1
(0)*| < ··· < |φ*
*′l*

(0)*| and |φ*
*′l*

(0)*| > e* max(*σm,τ*(b;e))
*.* (6.0.7)
*Accordingly, partition the segment* [0*,m*] *by introducing the division point parame-* *ters* 0 = *γ₀ < ··· < γl< γl*+1= *m,* *and use these choices to define an L¹ function by piecewise patching the functions* log *|φk| on the circle* T *according to the linear scaling of* [0*,*1) *to* [*γk/m,γk*+1*/m*)*:*

*g* *φ,γ*: [0*,*1) *→* R *∪{−∞},* 2*πiγk* <u>mt−γk</u> +1*−γk* (6.0.8) *g* *φ,γ*(*t*) := log *φke on t ∈* [*γk/m,γk*+1*/m*)*.*

*If there exists an m-tuple f₁,...,fm∈* QJ*x*K *of* Q(*x*)*-linearly independent formal* *functions with denominator types of the form* X *∞* <u>x</u> *n* *f* *i*

(*x*) = *ai,*0+ *ai,n*
*e* *i* *, ai,n∈* Z*,* (6.0.9) *n*=1
*n* [1*,...,bi,*1*· n*]*···* [1*,...,bi,r· n*]

*such that fi*(*φk*(*z*)) *∈* CJ*z*K *is the germ of a meromorphic function on |z| <* 1 *for*
*all pairs i* = 1*,...,m and k* = 0*,...,l, then*
Z

||1 ∗,γ|l 2|
|---|---|---|
||0 φ|′ k=1 k|
|1 1||l l 2|
|0 0|φ,γ φ,γ|k=1 k|

X *′* <u>1 |φk(0)|</u> 2*t · g* (*t*)*dt* + *γ* log *′* *m |φ* *k−*1

(0)*|*
*m ≤* log *|φ* (0)*|− τ*(b; e) Z Z X *′* (6.0.10) <u>1 |φk(0)|</u> max (*g* (*s*)*,g* (*t*)) *dsdt* + *γ* log *′* *m |φ* <u>k−1</u>

(0)*|*
= *′* *.* log *|φ* *l*

(0)*|− τ*(b; e)
*If moreover all functions fiare* a priori *assumed to be holonomic, the assumption* *|φ* *′l*

(0)*| > e* max(*σm,τ*(b;e))
*on φlin equation* (6.0.7) *can be relaxed to |φ* *′l*

(0)*| > e* *τ*(b;e)
*.*

Here, in *g* *∗*, we use the notation from (2.4.1) of the *increasing rearrangement* R₁ *∗* RR *function* of *g*. This is why we will often refer to quantities like 0 2*t · g* (*t*)*dt* =

[0*,*1]2 max (*|g*(*s*)*|, |g*(*t*)*|*) *dsdt* as to *rearrangement integrals*.

Remark 6.0.11 (Musical Notation). In the notation of Theorem2.5.1, we have *τ*(b) = *τ* *♭*

(b) = *τ*(b; 0). Our reason for the musical notation is to think of *τ* =
*τ* *♭*

(b) as the main reduction (flattening) of cruder values such as the value *τ* = *σm*
from [CDT24] when we remove the powers *n* e from (7.0.1), and of *τ* *♯*

(e) as the extra
term from adding those integrations to the original list of functions. *△*

Remark 6.0.12. In Theorem6.0.2(and all the other similar theorems that we prove), we may formally relax the denominator type (6.0.9) to allow for the looser form: *n* *e* *i*
[1*,...,bi,*1*· n* + *ci,*1]*···* [1*,...,bi,r· n* + *ci,r*]*,* (6.0.13)
for any fixed set of integers *ci,j*. This follows upon applying the original statement of our theorem where all the nonzero *bi,j*are changed to *bi,j*+*ε*, for some sufficiently small positive number *ε >* 0. This subsumes the denominator type (6.0.13) for all but finitely many *n*, and any finite initial string of coefficients can be made to have

any given denominator type by scaling. Then one takes the limit *ε →* 0, after noting that the bounds always depend continuously on the *bi,j*. *△*

As the special case *l* = 0 of a single analytic map *φ*, we record the extension of the bound (2.5.5):

Corollary 6.0.14. *Assume the same conditions and notation as in Theorem6.0.2,* *but consider more simply a single holomorphic mapping φ* : (D*,*0) *→* (C*,*0) *satis-* *fying |φ* *′*

(0)*| > e* *τ*(b;e)
*and such that the pullbacks φ* *∗* *f* *iare meromorphic functions* *on the open unit disc, that is, φ* *∗* *f* *i∈ M*(D)*. If either |φ* *′*

(0)*| > e* *σ* *m, or if all*
*functions fiare holonomic, then* ZZ Z1 log (max(*|φ*(*z*)*|,φ*(*w*)*|*) *µ*Haar(*z*)*µ*Haar(*w*) 2*t ·* (log *|φ*(*e²* *πit* )*|*) *∗* *dt* <u>T² 0</u> *m ≤* *′* = *′* *.* log *|φ* (0)*|− τ*(b; e) log *|φ* (0)*|− τ*(b; e) (6.0.15)

Remark 6.0.16. The *a priori* holonomicity cannot be dropped if we only assume *|φ* *′*

(0)*| > e* *τ*(b;e)
. More precisely, for any given datum (b;*φ*) in the statement of Corollary6.0.14(the case of a single map *φ* in Theorem6.0.2), *except* now with assuming the opposite inequality *|φ* *′*

(0)*| ≤ e* *σ* *m*, a simple inductive construction
demonstrates the following. If there is at least one *m*-tuple of Q(*x*)-linearly inde- pendent formal functions *{fi}* obeying the arithmetic and analytic conditions of the datum (b;*φ*), then there are continuum-many such *m*-tuples; this in particular implies non-holonomic such functions. To see the claim, upon keeping fixed *f₁,...,fm−*1, it suffices to show that *fm∈* QJ*x*K has continuum-many valid coefficient options *am,* P*•* *∈* Z in the form (6.0.9) with *em*= 0, under which the pulled back power series *cnz* *n* := *fm*(*φ*(*z*)) *∈* CJ*z*K has sub-exponentially small coefficients *|cn|* = exp(*o*(*n*)). (Compare with [BC22, § 6.4.2], [P´ol1923, § 6], or [Rob68, § 5].) We show that each successive coeffi- cient *am,n∈* Z has at least two valid options after all the preceding coefficients *am,*0, *...*, *am,n−*1have already been selected. This follows upon recursively expressing *c* *n*= *µnam,n− Pn*(*am,*0*,...,am,n−*1) with coefficient

Y *h* *µn*:= *φ* *′*

(0) *n* [1*,...,bm,i· n*] *i*=1
of sub-exponential growth by the prime number theorem, and *Pn∈* C[*x₀,...,xn−*1] polynomials that depend on the map *φ*. This gives the two distinct valid options *am,n∈{⌊Pn*(*am,<n*)*/µn⌋, ⌊Pn*(*am,<n*)*/µn⌋* + 1*}*, and altogether a construction of a set of *fm∈* QJ*x*K with cardinality 2 #N = #R. *△*

An essential technical feature in this section, and ultimately in the proofs of both TheoremsAandC, is the term *τ* *♯* accommodating added integrals to the principal denominators shape of Theorem2.5.1. We describe this feature on a few examples.

Basic Remark 6.0.17. To revisit the simplest example from Basic Remark2.6.3, let us compute the quantity *τ*(b; e) with

b = (0*,*0) t *,* e = (0*,*1)*.*

Clearly *τ* *♭*

(b) = 0, and we easily compute that
*♯*1 3 + (*ξ −* 1) 2 3 *τ* (e) = min =*,* 2 *ξ∈*[0*,*2]

attained at the midpoint *ξ* = 1. Hence we find the same value *τ*(b*,*e) = *τ* *♭*

(b) +
*τ* *♯*

(e) = 3*/*4 as when we use the cruder scheme b = (0*,*1)
t *,* e = (0*,*0)*, τ* *♭*

(b) = 3*/*4*, τ*
*♯*

(e) = 0*,*
and no improvement is made over § 2.5in this example. In a moment, we will revisit and refine the Diophantine approximation frame- work of [CDT21, § 2.1]. In that framework on our running example, we have aux- iliary functions (replicated to many variables) of the form *P* (*x*) + *Q*(*x*) log(1 *− x*), where *P,Q ∈* Z[*x*] are polynomials of degrees less than *D*. By the discussion in § 3.3.7, the lowest order monomial *βx* *n* of any such function is necessarily in de- gree *n ≤* 2*D −* 1, where the equality is attained uniquely by the Hermite–Pad´e ap- proximants which are essentially given by Legendre polynomials. Our proof scheme combines an analytic upper bound on the coefficient *β ∈* Q *×* with the arithmetic lower bound *|β|≥* 1*/*den(*β*) by the reciprocal of the denominator of the nonzero rational number *β*.PWe can directly see why in this case the finer denominators *∞ k* of log(1 *− x*) = *−k*=1*x /k* do not give any extra help in the arithmetic lower bound *|β|≥* 1*/*den(*β*). The denominator of the *x* *n* coefficient *β ∈* Q is estimated by the lowest common multiple of all integers from the interval [*n − D,n*] *⊃* [*n/*2*,n*].
As [*n/*2*,...,n*] = [1*,...,n*] (for every integer *k ∈* [1*,n*] has a unique 2-power mul-
tiple fitting into (*n/*2*,n*]), this in the situation is equal to the lowest common multiple [1*,...,n*] of the full initial string of integers: the estimate that we get from using [1*,...,k*] instead of *k* as the coefficients denominators in the function *f* (*x*) = log(1 *− x*). We also see that the finer denominators are expected to make a difference once we have at least *m ≥* 3 functions, as already [2*n/*3*,...,n*] is substantially smaller than [1*,...,n*]. (See also Basic Remark5.0.2.) *△*

Remark 6.0.18. Using a refined pair b *∈ Mm×r*(N) with an e *∈* N *m* instead of a crude concatenation with e ⇝ 0 may not always give an improvement in the estimate of Theorem6.0.2. Consider the case *m* = 3 with the situation with the proof of Theorem2.7.2, but with the finer types

b = (0*,*0*,*1) t *,* e = (0*,*1*,*0)*,*

giving a template of three functions with denominator types

*n*<u>x</u> *n* <u>x</u> *n* *x,,.* (6.0.19) *n* [1*,...,n*]

This choice for the array (b; e) has *τ* *♭*

(b) = *τ* *♯*
(e) = 5*/*9, with the latter reaching
the minimum over the whole interval *ξ ∈* [3*/*2*,*2]. But the type (6.0.19) is also covered by the cruder choice

b₀ := (0*,*1*,*1) t *,* e₀ = (0*,*0*,*0)*,*

that we made for the proof of Theorem2.7.2, and this basic choice gives in this case the better value *τ*(b₀; e₀) = *τ*(b₀) = 8*/*9 than *τ*(b; e) = 10*/*9. The reason for this is in how the denominators in the leading order coefficients of the auxiliary functions end up getting estimated in the proof of Theorem6.0.2; the rate *τ* *♭*

(b) + *τ* *♯*
(e)
serves as an upper bound, and that upper bound estimation turns out to be strict and lossful in the example at hand. We do not know whether or not the upper bound is an equality in the *m* = 14 case that we ultimately devise for the proof of TheoremA, but we expect it to be a fairly sharp denominator estimate, and possibly an equality. *△*

Example 6.0.20. We give one final example, which we will use in § 6.8to complete the proof of Theorem2.8.4. For the case   0 0  0 2  b =     *,* e = (0*,*0*,*1*,*0) 0 2 1 2

relevant to a set of four functions with denominator types

*nx* *n* *x* *n* *x* *n* *x,,,,* (6.0.21)
[1*,...,*2*n*] *n*[1*,...,*2*n*] [1*,...,n*][1*,...,*2*n*]
we have *♭*37*♯*7 21 *τ* (b) =*, τ* (e) =*, τ*(b; e) = = 2*.*625*,* 16 16 8 with the 7*/*16 value being attained on the identical interval minimizer *ξ ∈* [2*,*3]. But even the intermediate crude choice   0 0  0 2  b₀ =     *,* e₀ = (0*,*0*,*0*,*0)*,* 1 2 1 2

that minimally covers the types (6.0.21) within the framework of Theorem2.5.1 highlighted for the introduction, already gives <u>1 21</u> *τ*(b₀; e₀) = *τ*(b₀) = (1 *·* 0 + 3 *·* 2 + 5 *·* 3 + 7 *·* 3) = = 2*.*625*.* 16 8 In this case the value is the same, similarly to the situation in Basic Remark6.0.17. *△*

In contrast to the examples above, exploiting a refined pair (b; e) does often lead to strictly better results than are possible by capping up to some cruder e = 0 scheme. This is in particular true for the proof TheoremAlaid out in § 13. There we have a local system of rank *m* = 14 with added integrals, meaning *ei*= 1 for six of the indices, and *ei*= 0 for the remaining eight indices. Such a vector has *τ* #

(e) = 27*/*80 after a simple computation (13.0.5). Overall the fine *τ*(b; e) used
computes to 191*/*49 + 27*/*80 = 16603*/*3920 = 4*.*235459*...*. But with e = 0 types
in this example we do not get a better estimate than the rather poor 865*/*196 =

4*.*413265*...* of Remark13.0.7.
6.1. Horizontal integration. Our proof scheme follows precisely the *d → ∞* asymptotic method that we originally devised for our first solution [CDT21, route § 2.5] of the unbounded denominators conjecture. This was the idea that we dubbed a *cross-variables integration*, where the given single-variable functions *fi*(*x*) were replicated in *d →∞* splitting variables to form, using the Dirichlet box principle, a nonzero auxiliary function
X *k* *F* (*x₁,...,xd*) := *c*i*,*k*x* *k* 1 1 *··· x* *d* *d* *f* *i* 1 (*x₁*)*··· fid*(*xd*) *∈* QJ*x₁,...,xd*K ∖*{*0*},* i*∈{*1*,...,m}* *d* k*∈*[0*,D*] *d* *∩*Z *d* (6.1.1) with integer coefficients *c*i*,*k*∈* Z of sub-exponential asymptotic size

*|c*i*,*k*|* = exp (*od→∞*(*dD*))*,*

but yet with *F* (*x₁,...,xd*) vanishing to almost the highest conceivable order *α* at x =R 0. Curiously enough, in this scheme the Nevanlinna characteristic growth term T log + *|φ| µ*Haararose not as a circle integral *per se* (although the latter is also possible, by either [CDT21, § 2.3 or § 2.4], or by our discussion based [BC22] and [CDT24] in § 7below); but rather — by the standard Large Deviations bound mandating²⁰ that the low discrepancy set *D*(z) *< ϵ* on the high-dimensional torus *d −cϵ⁴d* T has measure at least 1 *− Ce* once *d ≥ d₀*(*ϵ*) — from the preponderant growth rate of the pulled-back monomials *φ*(*z₁*) *k* 1*··· φ*(*z* *d* ) *k* *d*. This is why we would describe such an approach as doing an integration in a cross-variables way, or “hori- zontally” if one pictures the dimension *versus* degree *versus* T (the complex analysis in any one fixed variable) aspects in the Diophantine approximation construction. One of the main findings of the present paper is a certain combination of § 3 and § 4which allows to actually improve the meaning here of the “highest conceiv- able vanishing order” *α* in (6.1.1). In the more rudimentary treatment in [CDT21, § 2], we had only *α* = *mdD/e−od→∞*(*dD*) in the parameter count for the number of linear equations to be solved in the unknown variables *c*i*,*k; this owes to the *e* *d* : 1 asymptotic volumes ratio for a standard high-dimensional simplex to its largest embedded subcube. We now explain how Corollary3.1.11, on the commutativity with Cartesian products of the formation of the vanishing filtration jumps sets, and the measure concentration material § 4work together to improve this vanishing order to *α* = *mdD/*2 *− od→∞*(*dD*). For simplicity, since we will anyway need this later on for the general form of Theorem6.0.2, we assume the strongest form of the Cartesian power structure (based on the holonomicity of the *fi*): Lemma3.2.14, stemming from the Chudnovsky–Osgood theorem coupled to Corollary3.1.11.

6.1.2. *The Thue–Shidlovsky idea.* This Lemma3.2.14ensures that the nonzero power series (6.1.1) has to posses a nonzero monomial *β* x
n = *βx* *n* 1 1 *··· x* *n* *d* *d* with n = (*n₁,...,nd*) *∈* [0*,* (*m* + *δ*)*D*] *d*, for any *δ >* 0 and *d*, once *D ≫δ,d*1. There- fore, in the linear system to solve for the total vanishing order in the Thue–Siegel lemma, we need not be concerned with the broad simplex region *|*n*| < α*, but instead we can simply vanish the coefficients of x n for all n ranging over the hy- percube [0*,* (*m − δ*)*D*] *d* (clearly, this is the hypercube of the maximal conceivable size in the parameter count), as well as for all n outside of the low discrepancy part of the slightly bigger hypercube [0*,* (*m* + *δ*)*D*] *d* (allowing us to also use the measure concentration for the component set of the vector n). It is essential here for the application of Theorem4.2.1to take *δ >* 0 sufficiently small in terms of the discrepancy parameter *ϵ*; then the parameter count goes through. (This step is contained in Lemma6.2.6.) The upshot is that in this construction, as *ϵ →* 0 (even- tually: after *D →∞,d →∞,δ →* 0), all the lowest order monomials *β · x* *n* 1 1 *··· x* *n* *d* *d*

in *F* (*x₁,...,xd*) have their exponent vectors (*n₁,...,nd*) asymptotically close to
some ordering of the set *{jmD/d* : 0 *≤ j < d}*. In particular, the total vanishing order is indeed close to *mdD/*2. It is this improvement over the *mdD/e* of [CDT21, Lemma 2.1.2] that recov- ers the *e* ⇝ 2 coefficient refinement under the elementary asymptotic framework of [CDT21, § 2]. At this point, the Thue–Shidlovsky argument further supplies

20This is just a restatement of Theorem4.2.1which we treated in detail in § 4. Indeed, the exponential function establishes an isomorphism of the measure spaces ([0*,*1]*d,µ*Lebesgue) and (T*d,µ*Haar), under which the box discrepancy functions correspond.

two similar, and equally crucial, improvements on both the top and bottom of the fraction (2.2.3). We next introduce these two improvements in turn, showcasing to the case of Corollary6.0.14for simplicity, following which we start on the proof of the general Theorem6.0.2.

6.1.3. *The archimedean sharpening.*
R Firstly, this asymptotic scheme allows by ele- mentary methods to improve the T log + *|φ| µ*Haarintegral to the strictly smaller R₁ 2*πit ∗* quantity 0 *t ·* (log *|φ*(*e*)*|*) *dt*. We have remarked already in [CDT21, § 2.3.3] that some improvement in the holonomy bound can be made by exploiting that, by Theorem4.2.1again, the monomials exponents k in (6.1.1) can be constricted to the low discrepancy part of the hypercube [0*,D*] *d*. In concrete heuristic terms, this means that as *d →∞*, the exponents vectors (*k₁,...,kd*) in (6.1.1) can be consid- ered as being close to some ordering of the set *{jD/d* : 0 *≤ j < d}*. In this way, upon noting that the largest value of *φ*(*z₁*) *k* 1*··· φ*(*z* *d* ) *k* *d*over all these orderings
occurs when (*k₁,...,kd*) is arranged in the same way as (*|φ*(*z₁*)*|,..., |φ*(*zd*)*|*), we
find the rearrangement integral Z1ZZ *∗*<u>1</u> *t*(log *|φ|*) (*t*)*dt* = log (max(*|φ*(*z*)*|, |φ*(*w*)*|*)) *µ*Haar(*z*)*µ*Haar(*w*) (6.1.4) 02T2

precisely in the refined preponderant growth rate based on the uniform distribution of not only the torus points z *∈* T *d*, but also of the monomials exponent vector k. An illustration of the saving thus made is in the explicit example of Figure8.1.15.

6.1.5. *The arithmetic sharpening.* To the uniform distribution of the leading order jet exponents n of *F* (*x₁,...,xd*), we can add yet another elementary application of the Law of Large Numbers: without changing (broadly speaking) the asymptotic size of the parameter count, we can insist that the *m* function species occur with equal frequency 1*/m* in all the split-variable products *fi*1(*x₁*)*··· fid*(*xd*) in the make up of (6.1.1). In other words, we can assume that *d ≡* 0 mod *m* and that the summation multi-index i in (6.1.1) is constricted to have each index *i₀ ∈{*1*,...,m}* arise *d/m* times as a component of i. This permits us to integrate over the *m* different denominator types of our *m* function species, under our condition on the denominators cap array b, and we find precisely (2.5.6) as the counterpart of (2.4.2).
6.2. The auxiliary construction. We start here the proof of Theorem6.0.2. In the case that all *fi*are *a priori* holonomic functions, we have the following improvement on [CDT21, Lemma 2.1.2]. For *d ∈* N*>*0and *ϵ ∈* (0*,*1], we denote by
*Pϵd*:= t *∈* [0*,*1] *d* : *D*(t) *< ϵ ⊂* [0*,*1] *d* (6.2.1)

the *ϵ*-discrepancy part of the *d*-dimensional hypercube, with *D* : [0*,*1] *d* *→* [0*,*1] being the normalized discrepancy function of Definition4.1.1. The image of this set under the analytic isomorphism exp : [0*,*1) *d* *→* T *d* *,* t *7→ e²* *πi*t will be denoted by *Tϵd⊂* T *d*. In these notations, a cruder form of Theorem4.2.1can be restated as the double limits

lim lim *µ*Lebesgue(*Pεd*) = 1*,* lim lim *µ*Haar(*Tεd*) = 1*.* (6.2.2) *ε→*0 *d→∞ ε→*0 *d→∞*

In the following, we fix an *m ∈* N*>*0and restrict the asymptotic parameter *d ∈* N*>*0 to the integers *≡* 0 mod *m*. For the plan outlined in § 6.1.5, we restrict the multi- index i in (6.1.1) to the equidistributed set

*Vm* *d*
:= *{*i : *∀i ∈{*1*,...,m},* #*{h ∈{*1*,...,d}* : *ih*= *i}* = *d/m}⊂{*1*,...,m}*
*d* *.* (6.2.3) This set still has the asymptotically full size *m* *d−o*(*d*) :

Lemma 6.2.4. *Under our standing assumption d ≡* 0 mod *m, we have*

*ddd*. *d* + *m −* 1 #*Vm*=<u>d d</u>*> m.* (6.2.5) *m* *,...,* *m* *m −* 1

*Proof.* The *m*-fold expansion X *d* *m* *d* = (1 +*...* + 1) *d* = *mj ,...,j*1 *m* j*∈*N *|*j*|*=*m*

has *d*+ *mm−−*1 1 terms, the maximal of which is the central multinomial coefficient with *j₁* = *···* = *jm*= *d/m*. □

Our Thue–Siegel construction (step(ii)of the general outline from § 2.12) is the following.

Lemma 6.2.6. *Suppose we have m* holonomic *power series f₁,...,fm∈* QJ*x*K*.* *Assume that each fi*(*x*) *has denominators of the crude type*

X *∞* <u>x</u> *n* *f* *i*

(*x*) = *ai,n*
*n*+1 *σ* *, for some A ∈* N*>*0*, B,σ ∈* N (6.2.7) *n*=0 *A* [1*,...,Bn*]

*and converges on a complex disc |x| < ρ, for some ρ ∈* (0*,*1)*.* *There exists a function*

*d₀* : N³ *×* (0*,*1) *×* (0*,*1) *→* N

*such that the following holds.* *For each ϵ ∈* (0*,*1)*, there is a δ* = *δ*(*ϵ*) *∈* (0*,ϵ*)*, such that for all d ≥ d₀*(*A,B,σ,ρ*; *ϵ*) *with d ≡* 0 mod *m, there exists asymptotically for D →∞ a nonzero d-variate for-* *mal function F*(x) *of the* (6.1.1) *form*

X Y*d* *F*(x) = *c*i*,*kx k *f* *i* *s* (*xs*) *∈* QJxK ∖ *{*0*},* (6.2.8) i*∈Vm* *ds*=1 k*/D∈Pϵd∩*Z *d*

*with c*i*,*k*∈* Z *integers, all bounded in absolute value by* P *|c*i*,*k*| < e* *ϵdD* *, and such that* *the power series expansion F*(x) = *b*nx n *of* (6.2.8) *obeys the following main* *requirement:*

*All the minimal order monomials β*nx n *in* (6.2.8)

(*⋆*)
*d* (6.2.9) *have an exponent vector* n *satisfying* n*/*((*m* + *δ*)*D*) *∈ Pϵ.*

Note that (*⋆*) implies in particular that *β*n*̸*= 0 for at least one such n in the set ((*m* + *δ*)*D*) *Pϵd∩* Z *d*.

Before we proceed with the proof, we collect some consequences of our condi- tion (*⋆*). In the following, we will consider *ϵ ∈* (0*,*1*/*4] which in the end will be let to approach zero. Throughout this § 6, we will write

## α := mdD/2. (6.2.10)

This notation reflects a related use of *α* as a vanishing parameter in [CDT21, § 2], see for example [CDT21, Lemma 2.1.2(1)]. In that previous paper, we (asymptotically) took *α* to be (of order) *mdD/e ∼ m*(*d*!) 1*/d* *D*, which here we improve to *mdD/*2.

Corollary 6.2.11. *In Lemma6.2.6, we have*

ordx=0*F*(x) *∈* [(1 *−* 2*ϵ*)*α,* (1 + 2*ϵ*) 2 *α*]*.* (6.2.12)

*Every multi-index* k = (*k₁,...,kd*) *in* (6.2.8) *has* max *d* *j*=1*kj≤md* <u>2α</u> *and admits a* *permutation ψ* = *ψ*k*of {*1*,...,d} such that kψ*(1)*≤···≤ kψ*(*d*)*and*

<u>2αj 2αj</u> 2 *−* 2*ϵα/*(*md*) *≤ kψ*(*j*)*≤* (1 +*ϵ*) 2 + 4*ϵα/*(*md*)*, ∀j ∈{*1*,...,d}.* (6.2.13) *md md* *Further, every exponent* n = (*n₁,...,nd*) *of minimal total order*

## n := |n| = ordx=0F(x)

*in the Taylor series of F*(x) *∈* QJxK *has a permutation π of {*1*,...,d} such that* *nπ*(1)*≤···≤ nπ*(*d*)*and*

2*αj/d² −* 2*ϵα/d ≤ nπ*(*j*)*≤* (1 + *ϵ*)2*αj/d²* + 4*ϵα/d, ∀j ∈{*1*,...,d},* (6.2.14)

*and for all u,v ∈* [0*,*1] *with u ≤ v it satisfies* X (1 *−* 2*ϵ*)(*v² − u²*)*α ≤ nπ*(*j*)*≤* (1 + 2*ϵ*) 2 (*v² − u²*)*α.* (6.2.15) *ud≤j<vd*

*Proof.* The partial degrees bound (6.2.13) is tautologically a rewriting of our defini- tion (6.2.10), but it is used to organize the analysis around the leading asymptotic parameter *α*. The estimate (6.2.12) follows from (6.2.9) upon noting that the ex- R₁ pected value E [*t ∈* [0*,*1]] = 0 *tdt* = 1*/*2, which by the Koksma–Hlawka inequality or an elementary bit of computation shows the implication

X*d* t *∈ Pϵd*=*⇒ tj∈* [*d/*2 *− ϵd,d/*2 + *ϵd*]*.* (6.2.16) *j*=1

In detail, the upper bound in (6.2.12) is by the chain of trivial estimates *|*n*|≤* (*m* + *δ*)*D*(*d/*2+*ϵd*) *≤* (1+*ϵ*)*mD*(*d/*2+*ϵd*) *<* (1+2*ϵ*)*mD*(*d/*2+*ϵd*) = (1+2*ϵ*)(2*α/d*)(*d/*2+ *ϵd*) = (1 + 2*ϵ*) 2 *α* implied by (6.2.16) for all the nonzero monomials *β*nx n (which form a nonempty set!) in (*⋆*). The lower bound is similar with using *|*n*|≥* (*m* + *δ*)*D*(*d/*2 *− ϵd*) *> mD*(*d/*2 *− ϵd*) = (2*α/d*)(*d/*2 *− ϵd*) = (1 *−* 2*ϵ*)*α* from (6.2.16) for all nonzero monomials *β*nx n in (*⋆*), and the proof of (6.2.15) is the same. For an arbitrary n from the leading order *|*n*|* = ordx=0*F*(x) jet (*⋆*), take a permutation *π* with *nπ*(1)*≤ nπ*(2)*≤···≤ nπ*(*d*). For the lower bound in (6.2.14), remark that the interval [0*,nπ*(*j*)] contains at least the *j* elements *nπ*(1)*,...,nπ*(*j*) of the component set *{nj}*. As n *∈* ((*m* + *δ*)*D*) *Pϵd*, the definition of discrepancy mandates that the interval [0*,nπ*(*j*)] = ((*m* + *δ*)*D*) *·* 0*,nπ*(*j*)*/*((*m* + *δ*)*D*) contains at most

*nπ*(*j*)*d/*((*m* + *δ*)*D*) + *ϵd < nπ*(*j*)*d/*(*mD*) + *ϵd* = *nπ*(*j*)*d²/*(2*α*) + *ϵd*

## of the components of n. Hence

*j ≤ nπ*(*j*)*d²/*(2*α*) + *ϵd,*

giving the claimed lower bound on *nπ*(*j*). For the upper bound in (6.2.14), the interval

*nπ*(*j*)*,*((*m* + *δ*)*D*) = ((*m* + *δ*)*D*) *· nπ*(*j*)*/*((*m* + *δ*)*D*)*,*1

contains at least the *d − j* + 1 elements *nπ*(*j*)*,...,nπ*(*d*)of the component set *{nj}* of our n *∈* ((*m* + *δ*)*D*) *Pϵd*. Thus, as before,

*d − j* + 1 *≤ d ·* 1 *− nπ*(*j*)*/*((*m* + *δ*)*D*) + *ϵd*

*≤ d − nπ*(*j*)*d/* ((1 + *ϵ*)*mD*) + *ϵd* = *d − nπ*(*j*)(1 + *ϵ*) *−*1 *d²/*(2*α*) + *ϵd*

completing the proof of (6.2.14). Finally, the bounds (6.2.13) follow by the same proof. □

6.3. The box principle step: proof of Lemma6.2.6. Our proof combines the classical Thue–Siegel lemma [BG06, Lemma 2.9.1] and Lemma3.2.14on the func- tional bad approximability combined with the product structure of the vanishing filtration jumps, following the plan we laid out in § 6.1.2. *Proof of Lemma6.2.6.* The first parameter to consider is the *ϵ* that we use to mea- sure the discrepancy from *µ*Lebesgue*,*[0*,*1)or *µ*Haar; this will be the last parameter which we let approach 0 in the proof. Then, in terms of the exponential decay rate function *κ*(*ϵ*) := *ϵ⁴/*300 *>* 0 in Theorem4.2.1, we take any *δ ∈* (0*,ϵ*) small enough to have
<u>m − δ</u>*−κ*(*ϵ*) *−ϵ*4*/*300 *> e* = *e.* (6.3.1) *m* + *δ* *d* We then set up a linear system of *M ≤* 2 ((*m − δ*)*D*) linear equations in the *N* = *d* (*m − od→∞*(1))*D*) unknown coefficients *c*i*,*kin the function template form (6.2.8), by requiring that in the Taylor series expansion

X Y*d*X *F*(x) = *c*i*,*kx k *f* *i* *s* (*xs*) = *β*nx n *,* (6.3.2) i*∈Vm* *ds*=1 n*∈*N*d* k*/D∈Pϵd∩*Z *d*

all coefficients *β*nvanish whenever either max *d* *j*=1*nj≤* (*m−δ*)*D* or n *∈/* (*m*+*δ*)*D·Pϵd*. Once the dimension *d ≫ϵ,δ*1 is sufficiently big, Theorem4.2.1and Lemma6.2.4 show that the number *N* of free parameters *c*i*,*kin our linear system will exceed the quantity *d d* *N >* (*m − δ/*2)*D >* 2 (*m − δ*)*D ≥ M.* (6.3.3) In the Siegel lemma, this gives a *Dirichlet exponent* <u>M 1</u> *<* *d* = *od→∞*(1)*.* (6.3.4) *N − M*<u>1 m−δ/2</u> 2 *·* *m−δ* *−* 1

For the height of our linear system, a simple estimate based on the prime number theorem shows that the system can be expressed into the form A *·* y = 0, to be solved nontrivially for an integer vector y *∈* Z *N* of a small height, with some *M×N* integer matrix A *∈* M*M ×N*(Z) whose entries are bounded in absolute value by *C₀*(*A,B,σ,ρ*) *α*. Here, *C₀*(*A,B,σ,ρ*) is a simple computable function, immaterial to us, in the parameters *A,B,σ,ρ* that we assume for the form (6.2.7)

of the functions *fi*(*x*) (archimedeanly convergent on *|x| < ρ*). At this point (6.3.4) and [BG06, Lemma 2.9.1] prove that, once *d ≫ϵ,δ*1 and then *D ≫d*1, there exists a nonzero formal function *F*(x) *∈* QJxK ∖ *{*0*}* of the form (6.3.2), in which all coefficients *c*i*,*j*∈* Z on the left-hand side are rational integers smaller than *e* *ϵdD* in absolute value, and having on the right-hand side the vanishing of all *β*n= 0 with *d* n *∈/* (*m* + *δ*)*D·Pϵd*, as well as for all n *∈/* [0*,* (*m − δ*)*D*]. The desired property (*⋆*) (see Equation6.2.9) now follows by Lemma3.2.14, applied with *ε* := *δ/*2, after noting our assumption that *f₁,...,fm*are holonomic functions. □

The condition in Lemma6.2.6that all *fi*are holonomic functions is met by the hypotheses in Theorem6.0.2currently under proof. Indeed, an *a priori* holo- nomicity is either directly an assumption, or else the stronger positivity condi- tion (6.0.7) is imposed. By Andr´e’s holonomicity criterion (Corollary2.6.1, also outlined in § 2.12, and completely proved in the self-contained § B), upon applying <u>d</u> *eiei* to *fi*(*x*) the differential operator *x* *dx* to remove the extra *n* terms from the denominators of (6.0.9) (and observing that, thanks to the chain rule, the *d/dx* derivation preserves the meromorphicity condition *φ* *∗* *l* *f* *i∈ M*(D)), the condition log *|φ* *′l*

(0)*| > σm≥ bi,*1+*...* + *bi,r*by itself forces *fi*to be a holonomic function.
This places us into a position to apply Lemma6.2.6. In the following, we will fix an “auxiliary function” *F*(x) *∈* QJxK ∖ *{*0*}* supplied by that lemma, and write *δ* := *δ*(*ϵ*) for the *δ ∈* (0*,ϵ*) under the thesis of the lemma. At the end of the proof we will let, in this order, *D →∞*, *d →∞*, and *ϵ →* 0, remembering that the latter also in particular makes *δ →* 0.

6.4. Seeding. Consider now a nonzero minimal order monomial *β* x
n in *F*(x). Thus *β* := *β*n*∈* Q *×* is a nonzero rational number of a certain denominator cap inherited from (6.0.9), that we will study in § 6.6below, and the exponent n =
(*n₁,...,nd*) *∈* ((*m* + *δ*)*D*) *Pϵd*with *δ < ϵ* has *n* := *|*n*|* = *n₁* +*...* + *nd∈* [(1 *−*
2*ϵ*)*α,* (1 + 2*ϵ*) 2 *α*] by Corollary6.2.11. *Until the end of the proof, we fix this minimal* *order exponent* n*, and then upon relabeling the variables x₁,...,xd, we may and* *will assume that n₁ ≤ n₂ ≤···≤ nd.* We turn now to the piece of the argument — which we omitted from the intro- ductory sketch § 6.1(but we briefly described in § 2.13.10of our general introduc- tion), — needed to get the stronger bound (6.0.8) in place of the more basic special case (6.0.15). The idea is to partition the indexing set *{*1*,...,d}* into *l*+1 groups so as to use the map *φk*in the analytic variable *zj*for the case *γk/m ≤ j/d < γk*+1*/m*, for *k* = 0*,...,l*, with the understanding that *γl*<u>+1</u>*/m* = 1 and equality is meant on *d d* the right-hand side condition for *k* = *l*. Let Φ : D *→* C be the diagonal map thus defined from using *φk*(*zj*) for its *j* th coordinate function, where *k* = *k*(*j*) *∈{*0*,...,l}* is uniquely determined by *j ∈{⌈γkd/m⌉,..., ⌈γk*+1*d/m⌉−* 1*}* (and *k* = *l* for *j* = *d*). This is a holomorphic mapping with Φ(0) = 0, and — clearing a common holomor- phic denominator for the meromorphic functions *fi*(*φk*(*z*)), 1 *≤ i ≤ m*, 0 *≤ k ≤ l*, — there is a holomorphic function *h ∈O*(D) with *h*(0) = 1 and

*∗ d* *G*(z) := *h*(*z₁*)*··· h*(*zd*) *·* (Φ *F*)(z) *∈O* D (6.4.1)

holomorphic on some neighborhood of the closed unit polydisc. By construction, the z n coefficient of *G*(z) equals²¹     *l*X*′* nX  *′k* [z]*{G*(z)*}* = *β ·* exp   *nj* log*φ* (0)*,* (6.4.2) *k*=0 <u>dγk</u> *≤j<* <u>dγk+1</u> *m m*

where the dash in the inner summation is to remind us that for *k* = *l* the term *j* = *d* is supposed to also be included into the sum. By Lemma6.2.11, the inner sum over *j* satisfies

2+1 2<u>α</u> X 2 2+1 2<u>α</u> (1 *−* 2*ϵ*)(*γk− γk*) 2 *≤ nj≤* (1 + 2*ϵ*) (*γk− γk*) 2

*.* (6.4.3)
*m* <u>dγ dγ</u> *m* *m* <u>k</u>*≤j<* *m* <u>k+1</u>

6.5. Equidistribution. There are at least two ways [CDT21, § 2.4 or § 2.5] to handle the archimedean growth term in a manner compatible with our finer anal- ysis. The Vandermondian damping factors of [CDT21, § 2.5] are based directly on the Cauchy formula, and are more in line with the cross-variables integration technique that we exploit to carry out § 6.1.3and § 6.1.5. The Poisson–Jensen method [CDT21, § 2.4] is based on a lexicographical induction lemma [CDT21, Lemma 2.4.1] suggested to us by Andr´e; this approach is closer in spirit to our treatment in § 8. The third proof [CDT21, § 2.3] of our original holonomicity the- orem for the solution of the unbounded denominators conjecture does not seem to apply to the present refinement. Our choice hence will be to stick to the Vandermondians method for the details of the current section (nevertheless referring to [CDT21, § 2.5.1] for some of basic and well-known facts of potential theory).
6.5.1. *Vandermondians.* To set up our damping factor, we collect here some basic facts from the logarithmic potential theory in the complex plane. Given (a block of) variables z = (*z₁,...,zd*), we define
 2 *d−*1  1 *z₁ z₁ ··· z₁* Y  1 *z₂ z₂* 2 *··· z₂* *d−*1 
*V* (z) := (*zi− zj*) = det ....  *∈* Z[*z₁,...,zd*] ∖ *{*0*}.* (6.5.2)
...... *···*.. 
*i<j* 1 *zdzd* 2 *··· z* *d* *d−*1

As in [CDT21, § 2.5.1], we note: Q Lemma 6.5.3 (Fekete). *The supremum of |V* (z)*|* =1*≤i<j≤d|zi−zj| over the unit* *polycircle* z *∈* T *d* *is equal to d* *d/*2 *, with equality if and only if the points z₁,...,zd* *are the vertices of a regular d-gon.*

Lemma 6.5.4 (Bilu). *There are functions c*(*ε*) *>* 0 *and d₀*(*ε*) *∈* R *such that, for* *every ε ∈* (0*,*1]*, if d ≥ d₀*(*ε*) *and* z = (*z₁,...,zd*) *∈* T *d* *is a d-tuple with discrepancy* *D*(z) *≥ ε, then* Y2 *|V* (z)*|* = *|zi− zj| < e* *−c*(*ε*)*d*

*.* (6.5.5)
1*≤i<j≤d*

21Formally exponentiating the additive notation, choosing any branch for the logarithm.

*Proof.* See the proof in [CDT21, Lemma 2.5.8], which in turn is closely based on Bombieri and Gubler’s treatment [BG06, page 103] of Bilu’s equidistribution theorem for points of small canonical height on linear algebraic tori. □

*At this point, we fix an ϵ >* 0 *and a δ ∈* (0*,ϵ*) *until the end of the proof, and we* *assume d ≥ d₀*(*ϵ,δ*)*.*

6.5.6. *Holomorphic dampener.* We suppose now the *{*1*,...,d}* partitioning into *l*+1 consecutive blocks from § 6.4, and we write z = z
(0) *,...,*z
(*l*) for the corresponding
variable blocks. Explicitly, z

(*k*) enlists, in increasing labels, the variables *zj*where
*γkd/m ≤ j < γk*+1*d/m*, and the end term *j* = *d* is assumed to be included in the case *k* = *l*. Following [CDT21, § 2.5.14], we will dampen the integrand in the Cauchy integral formula for the coefficient (6.4.2) by using the following choice of multivariable holomorphic multiplier:

Y*l M* *W*(z) := *V* z

(*k*) *∈* Z[z] ∖ *{*0*},* (6.5.7)
*k*=0 where *M* is a large integer parameter to be selected in the proof.

6.5.8. *Cross-integration.* The idea for the cross-integration is simple. Consider z *∈* T *d* on the high-dimensional unit torus. If one of our *k ∈ {*0*,...,l}* blocks has discrepancy *D* z
(*k*) *≥ ϵ >* 0, Lemma6.5.4tells us that the corresponding term
*V* z

(*k*) in (6.5.7) is uniformly²² exponentially small in *−d²*. This, in combination
with Lemma6.5.3used as a uniform upper bound on the other factors *V* z

(*q*) for
*q ∈ {*0*,...,l}* ∖ *{k}*, entails that the overall damping factor *W*(z) decays at the exponential rate *−Md²*, uniformly in *d ∈* N*>*0and z

(*q*) : *q ∈{*0*,...,l}* ∖ *{k}*.
This proves that *−c* *′*

(*ϵ*)*Md²*
sup *{|W*(z)*|} < e,* (6.5.9) z*∈*T *d* *∃k*: *D*(z

(*k*) )*≥ϵ*
with some function *c* *′*

(*ϵ*) *>* 0 depending on *ϵ* but not on *d*.
In addition, momentarily using *d* = *d₀* +*...* + *dl*to denote the partition of the variable slot cardinalities, Lemma6.5.3also implies the uniform exp(*o*(*Md²*)) upper bound Y*l* *Md /*2 sup *|W*(z)*|≤ d* *k* *k* *≤ d* *Md/*2

*.* (6.5.10)
z*∈*T*dk*=0

The effect of using a multiplier with (6.5.9) and (6.5.10) is roughly the follow- ing. Since the monomial exponent vectors k in the make up of *G* via (6.2.8) have asymptotically uniformly distributed components *{kj}⊂* [0*,D*], the rearrangement inequality brings out the function (6.0.8) and entails in the limit for the product *W*(z)*G*(z) to sift out the mean growth rate Z1 exp *D t ·* (*gφ,γ*) *∗*

(*t*)*dt*
0

as a uniform z *∈* T *d* supremum. We will make this into a precise argument below.

22As a function of *d ∈* N*>*0, but for the fixed *ϵ >* 0.

With this plan in mind, we turn to step(iii)of the general outline from § 2.12. We study analytically the coefficient *β ∈* Q *×* of x n in *F*(x). To approach it, we express (6.4.2) by a Cauchy integral:     *l*X*′* X  *′k* *β ·* exp   *nj* log*φ* (0) *k*=0 <u>dγk</u> *≤j<* <u>dγk+1</u> *m m* = [z n]*{G*(z)*}* (6.5.11) h i = *z₁* *n* 1 +*M* *··· z* *d* *n* *d* +*dM* *{W*(z)*G*(z)*}* Z <u>W(z)G(z)</u> = *n* 1 +*M n*2+2*M nd*+*dM* *µ*Haar(z)*.* T*dz₁ z₂ ··· zd*

Consequently, estimating the latter integrand pointwise by the supremum, we derive an analytic upper bound on the nonzero rational number *β ∈* Q *×* :

||||
|---|---|---|
||l||
|T|k=0|≤j<|
|||l|
|T||k=0|

  X  X  *′k* *|β|≤* exp sup*{*log *|WG|}−*  *nj* log *|φ* (0)*|* *d* <u>dγk dγk+1</u> *m m*     X  X  *′k* *≤* exp sup*{*log *|W*(z)*F*(Φ(z))*|}−*  *nj* log *|φ* (0)*|* + *Oh*(1)*.* *d* <u>dγk dγk+1</u> *m≤j<m* (6.5.12) Here, since *|φ* *′l*

(0)*| >* 1 and this is an upper bound, we have legitimately removed the
dash proviso in the inner summation over *j*. We further rework (6.5.12) using (6.4.3) and apply an Abel summation to obtain (recalling for the boundary terms that *γl*+1= *m* and *γ₀* = 0), the following bound on log *|β|*:

||l 2+1|2 ′k|
|---|---|---|
|T|2 k=0 k ′l|k l 2|
|T||2 k=1 k|

X <u>α</u> *≤* sup*{*log *|W*(z)*F*(Φ(z)))*|}−* (*γ − γ*) log *|φ* (0)*|* + *O*(*ϵα*) *d m*

X *′* <u>α |φk(0)|</u> = sup*{*log *|W*(z)*F*(Φ(z)))*|}− α*log *|φ* (0)*|* + *γ* log *′* + *O*(*ϵα*)*.* *d m |φk−*1(0)*|* (6.5.13) At this point we follow [CDT21, § 2.5.14] to upper-estimate the supremum term in (6.5.13). From (6.2.8), the triangle inequality yields as a pointwise upper bound over z *∈* T *d* :   X*d*  log *|F*(Φ(z))*|≤* max *kj*log*|*Φ*j*(*zj*)*|* + *O*(*ϵα*) + *o*(*α*)*,* (6.5.14) k*/D∈Pϵd∩*Z*d* *j*=1 

where the splicing notation for the univariate components of the multivariable map (which we defined in § 6.4above)

## Φ(z) =: (Φ₁(z₁),...,Φd(zd))

uses Φ*j*(*zj*) := *φk*(*zj*) for the unique *k* = *k*(*j*) *∈{*0*,...,l}* determined by the *γ* rule spelled out in § 6.4.

6.5.15. *The numerical integration.* Upon infinitesimally scaling down *z 7→* (1 *− ε*)*z* the coordinate of the unit disc D, and taking the *ε →* 0 limit at the very end, we may and do assume that none of the holomorphic functions *φ₀,...,φl∈O*(D) have any zeros lying on the unit circle T. For ease of notation later, we define *Tγd,ϵ*:= *{*z *∈* T
*d* : *∀k,D*(z

(*k*) ) *< ϵ}*. We
denote *d*

(*k*) := *⌈γk*+1*d/m⌉−⌈γkd/m⌉* the length of the z
(*k*) variable block, and we
write z =: *e²* *πi*s in block form z = (z

(0) *,...,*z
(*l*) ), so that z *∈ Tγd,ϵ*is tantamount to
having *D*(s

(*k*)
) *< ϵ* for every *k* = 0*,...,l*. Given a vector w = (*w₁,...,wd*) *∈* R
*d*, let us admit a slight abuse of notation and denote by w *∗* =: (*w₁* *∗* *,...,wd* *∗* ) the *increasing²³ rearrangement vector* of the component set of w. By Corollary6.2.11, the running condition k*/D ∈ Pϵd*implies 2<u>α</u> *kj∗*= *D*(*j/d*) + *O*(*ϵD*) = (2*j/d*) + *O* (*ϵα/d*)*, j* = 1*,...,d.* (6.5.16) *m*

(*k*) *d*
(*k*)
(*k*) (*k*)) *∗*
Similarly, for s *∈* [0*,*1) with *D*(s) *< ϵ*, the increasing rearrangement (s) has components

(*s*

(*k*) ) *∗* *ℓ*= *ℓ/d*
(*k*) + *O*(*ϵ*)*, ℓ* = 1*,...,d*
(*k*)
*.* (6.5.17)
Since all the coordinate functions log*|*Φ*j|* = log *|φk*(*j*)*|* : T *→* R are of bounded variation, Koksma’s inequality (see, for instance, [CDT21, § 2.5.1] for a discussion and further references) implies that for *j ∈* [*⌈γkd/m⌉, ⌈γk*+1*d/m⌉*), 2*πi*(*s*

(*k*) ) *∗* *ℓ*2*πiℓ/d*
(*k*)
log*|*Φ*j*(*e*)*|* = log *|φk*(*e*)*|* + *O*(*ϵ*)*.*

Thus, by Koksma’s inequality again, we arrive at the definition of the function (6.0.8): P*k−*1 (*h*) (*k*) *g* *φ,γ*(*j/d*) = log *φke²* *πi*(*j−h*=0*d*)*/d* + *O*(1*/d*)*.*

The increasing rearrangement notation then reads:

|P||∗|
|---|---|---|
|2πi j−|d /d||
|||j|

*k*(*j*)*−*1 (*h*) (*k*(*j*)) *∗,γ h*=0 *g* *φ*(*j/d*) = log *φk*(*j*)*e* + *O*(1*/d*)*,* (6.5.18)

where the index *k* = *k*(*j*) *∈{*0*,...,l}* is determined by the rule of § 6.4, which at these arguments reads: *j/d ∈* [*γk/m,γk*+1*/m*). In summary, we have proved that *∗ ∗,γ* (Φ*j*(*zj*)) *j* = *gφ*(*j/d*) + *O*(*ϵ*) + *O*(1*/d*)*.*

Koksma’s inequality and the rearrangement inequality now yield a numerical inte- gration estimate:

t *∈ Pϵd, t₁ ≤···≤ td,* z *∈ Tγd,ϵ< ϵ* =*⇒*

X*d*X*d*(6.5.19) 2*tj·* log*|*Φ*j*(*zj*)*|≤* (2*j/d*)*gφ* *∗,γ* (*j/d*) + *O*(*ϵd*) + *O*(1)*.* *j*=1 *j*=1

Therefore (6.5.14) and (6.5.19) imply the following upper estimate:   X*d* 1 *∗,γ* *α α* sup *{*log *|F*(Φ(z))*|}≤* 2(*j/d*) *· gφ*(*j/d*) + *O*(*ϵα*) + *O* + *o*(*α*)*.* z*∈Tγd,ϵ dj*=1*m d* (6.5.20)

23Or rather, nondecreasing.

At this point, Koksma’s inequality applies yet again to prove the following estimate, uniformly on the well-distributed part *Tγd,ϵ⊂* T *d* : Z1 <u>α</u>*∗,γ*<u>α</u> sup *{*log *|F*(Φ(z))*|}≤ ·* 2*t · gφ*(*t*)*dt* + *O*(*ϵα*) + *O* + *o*(*α*)*.* (6.5.21) z*∈Tγd,ϵ m*0*d*

6.5.22. *Noise canceling.* To handle the complementary (badly distributed) part of the integration torus T
*d*, we select the “sufficiently big” exponent *M* of the damping Vandermondian: <u>supTlog|Φ| α</u> *M* := *′* 2 *,* (6.5.23) *c* (*ϵ*) *d*

where *c*(*ϵ*) is the function from (6.5.9), and we recall that we have assumed the condition *d ≥ d₀*(*ϵ*) in that lemma. On the poorly distributed part T *d* ∖ *Tγ,ϵ* *d* we get: sup *{*log *|W*(z)*F*(Φ(z))*|}* = *O*(*ϵα*) + *o*(*α*)*.* z*∈*T*d*∖*Tγd,ϵ* (6.5.24)

Putting together (6.5.21), (6.5.24), and Lemma6.5.3, we derive the uniform esti- mate Z1 <u>α</u>*∗,γ*<u>logd</u> sup *{*log *|W*(z)*F*(Φ(z))*|}≤ ·* 2*t · gφ*(*t*)*dt* + *Oϵα* + *O*(*ϵα*) + *o*(*α*)*.* z*∈*T*m*0*d* (6.5.25)

6.5.26. *The Cauchy bound.* Our upper bound on the leading x
n coefficient *β* now follows as the combination of (6.5.13) and (6.5.25) Z

|1|l|
|---|---|
|φ ∗,γ|k 2 ′k|
|0|2 k=1|

X <u>α</u>*′l*<u>α</u> log *|β|≤ ·* 2*t · g* (*t*)*dt − α*log *|φ* (0)*|* + *γ* log *|φ* (0)*|* *m m* (6.5.27) <u>logd</u> + *Oϵα* + *O*(*ϵα*) + *o*(*α*)*.* *d*

This asymptotic inequality, upon taking the limits in the order *α →∞,d →∞*, and *ϵ →* 0, already proves the special case b = 0*,*e = 0 of the theorem, whereby *β ∈* Z ∖ *{*0*}* is a nonzero rational integer and therefore at least one in magnitude. To complete the general case, it remains to estimate the denominator of the leading order coefficient *β ∈* Q *×* in *F*(x).

6.6. Denominator arithmetic. This is a new aspect which we did not encounter in [CDT21]. We consider all the possible combinations (6.2.8) with *c*i*,*k*∈* Z, and in those, we estimate prime-by-prime the worst possible denominator that may arise in a leading order monomial coefficient *β*, under the premises of Lemma6.2.6and the denominator types (6.0.9). We prove exp *ατ*
*♭*

(b) + *o*(*α*) as the best-possible (ex-
act) formula in the e = 0 case. For the general case with added integrals, the exact denominator worst-case analysis seems subtle — especially if in the actual *m* = 14 case in § 13of our main application one tries to consider the finer denominators we indicate by Remark10.2.3; — but we provide a handy upper estimate which turns out to be the quantity exp *ατ* *♭*

(b) + *ατ* *♯*
(e) + *o*(*α*) = exp (*ατ*(b; e) + *o*(*α*))
of the statement of Theorem6.0.2. We suspect our estimate to be pretty sharp in the case that we use for the proof of TheoremA.

6.6.1. *A preview on τ*
*♯* *.* It is plain from the way these growth rates *τ* *♭*

(b) and *τ* *♯*
(e)
are added up that we are separately estimating the extra denominators that the fac- tors *n* *e* *i*introduce from (6.0.9). The parameter *ξ ∈* [0*,m*] of the definition (6.0.6) of *τ* #

(e) is used for the cutoff in Lemma5.0.4to decide for which primes *p* to estimate
the added power of *p* in den(*β*) based on the lemma, and for which primes to esti- mate it based, instead, directly on the remark that every product *fi*1(*x₁*)*··· fid*(*xd*) has only a limited number of factors involving “extra P *n* denominators” in (6.0.9): *m* namely, precisely (*i*=1*ei*)*d/m* of the *d* factors contribute, if we count with mul- tiplicities *n* *e* *i*. For the primes *p ≤ ξD*, we use the latter trivial estimate; for the range *p > ξD*, we estimate by Lemma5.0.4using that the leading *≺*-order exponent vector n is, upon relabeling the variables, close to (*mD/d,*2*mD/d,...,dmD/d*). This means looking respectively into the left-hand side and the right-hand side P P of the identityi*,*k*c*i*,*kx k *f* *i* 1 (*x₁*)*··· fim*(*xm*) =m*β*mx m. In our *d →∞* asymp- totic, our *≺*-leading exponent vector n *≈* (*mD/d,*2*mD/d,...,dmD/d*) realizes once again the cross-variables dimension, with an integration variable *t* := *jm/d ∈* [0*,m*] that leads up to the function max(*ei*) *· Iξm*(*ξ*) of Definition6.0.1. More precisely, recalling that we will take *ϵ →* 0 in the end, which will automatically force *δ →* 0, R*m*+*δ* the latter emerges as the 0 Riemann integral of the

<u>maxi(ei) [max(1,tD − D),tD]</u> log *dt* *D* gcd*{*[1*,...,ξD*]*,*[max(1*,tD − D*)*,tD*]*}*

estimates from Lemma5.0.4. As this latter estimate goes “across the variables,” it only “sees” the *n* *e* *i*exponents through their common capping max *i* (*ei*), based on the remark that, separately in every variable *xj*, all the terms [*x* *n* *j*] *fi*(*xj*) have added denominators multiplying at most by *n* max*i* (*ei*); this has to be taken uniformly in *i ∈{*1*,...,m}* (hence the maximum over *i*), as each given function species *fi* will occur from some product of (6.2.8) at every single coordinate *xj*. To leverage that many of the *fi*could have smaller added denominators *n* *e* *i*than the common *n* max*i* (*ei*) capping of this cross-variable denominator estimation, we use a balancing parameter P *ξ* and directly estimate the primes *p ≤ ξD* from the multiplicity density *m* (*i*=1*ei*)*d/m* of affected factors in each product *fi*1(*x₁*)*··· fim*(*xd*), in which an extra *p* *e* *i*denominator could possibly be hiding (this is a conservative estimate!). We now execute both points *τ* *♭*

(b) and *τ* #
(e) of this den(*β*) majorization pro-
gram. In these denominator estimates, the essential point is that our *≺*-minimal exponent n *∈* (*m* + *δ*)*D·Pϵd*in *F*(x) has uniformly distributed components, but the corresponding information on k *∈ D · Pϵd*is now ignored. (It is conceivable that the latter could be also exploited to give a more precise bound; however, we were unable to do that in our applications at hand.) This is the exact opposite to the archimedean growth estimate in § 6.5.

6.6.2. *The τ*
*♭*

(b) *piece.* Consider any of the lowest order exponent vectors n = (*n₁,...,nd*) *∈* (*m* + *δ*)*D·Pϵd,*
as given by Lemma6.2.6. Recall that in § 6.4we relabeled the coordinates to assume — simply for a notational convenience — that our n has nondecreasing components: *n₁ ≤···≤ nd*. Then, by Corollary6.2.11, we have

*nj≤* (1 + *ϵ*)*mD*(*j/d*) + 2*mϵD* (6.6.3) *≤ mD*(*j/d*) + 3*mϵD, j* = 1*,...,d.*

We need to compute the lowest common denominator of all the nonzero rational numbers *β ∈* Q *×* that may arise as the x n coefficient in any product

*x* *k* 1 1 *··· x* *k* *d* *d* *· gπ*(1)(*x₁*)*··· gπ*(*d*)(*xd*) *∈* QJxK (6.6.4)

with some arbitrary k *∈D·Pϵd*, some arbitrary permutation *π* of *{*1*,...,d}*, and for each *i ∈{*1*,...,m}*, some arbitrary formal functions

M *∞* <u>x</u> *n* *g* 1+(*i−*1)*d/m*(*x*)*,...,gid/m*(*x*) *∈* Z*.* (6.6.5) *n*=0
[1*,...,bi,*1*· n*]*···* [1*,...,bi,r· n*]

This means nothing more nor less than the lowest common multiple of all products

Y *m d/m*Y Y*r* 1*,...,bi,h· nπ*((*i−*1)*d/m*+*s*)*, π ∈ Sd,* (6.6.6) *i*=1 *s*=1 *h*=1

as *π* ranges over all permutations of *{*1*,...,d}*. We handle (6.6.6) with a prime-by-prime determination of the maximizing val- uation. The following simple lemma is where the special condition (6.0.3) on the denominators shape matrix b is used, in all our theorems in §§ 6,7.

Lemma 6.6.7. *For every prime p, every vector* (*c₁,...,cm*) *∈* N *m* *of the form*

0 = *c₁* = *···* = *cu< cu*+1= *···* = *cm*=: *c,* (6.6.8)

*and every nondecreasing sequence n*(1) *≤ ··· ≤ n*(*km*) *consisting of km positive* *integers, the following equality holds:* ( *m k* ) Y Y max val*p*[1*,...,ci· n*(*π* ((*i −* 1)*k* + *s*))] *π∈Skm* *i*=1 *s*=1 ( *m k*

) (6.6.9)
Y Y = val*p*[1*,...,ci· n* ((*i −* 1)*k* + *s*)]*.* *i*=1 *s*=1

*In other words, as π ∈ Skmranges through all permutations of {*1*,...,km}, the* *identity permutation π* = id *maximizes the p-adic valuation in* (6.6.9)*.*

*Proof.* The condition (6.6.8) simplifies the requisite product (6.6.9) to

Y *m*Y*k* [1*,...,c · n*(*π* ((*i −* 1)*k* + *s*))]*.* (6.6.10) *i*=*u*+1 *s*=1

The lowest common multiple [1*,...,N*] of the first *N* positive integers has *p*-adic valuation equal to <u>log</u> log <u>N</u> *p*, and so the quantity in (6.6.9) under maximization is exactly equal to

X *m*X*k*j <u>logc logn (π ((i − 1)k + s))</u> k +*.* (6.6.11) *i*=*u*+1 *s*=1 log*p* log*p*

From the *km* positive integers *{n*(1)*,...,n*(*km*)*}*, we have to pick *k*(*m − u*) with pairwise distinct indices to maximize the sum (6.6.11). Clearly this is maximized

by picking the *k*(*m − u*) largest available numbers *n*(*•*), so in particular our mono- tonicity assumption on *n*(*•*) gives that (6.6.11) is maximized by the identity per- mutation *π* = id, with maximum

X *km*j <u>logc logn(j)</u> k +*.* □ log*p* log*p* *j*=*ku*+1

Applying (6.6.3) on the nondecreasing sequence n, together with our condi- tion (6.0.3) on the *m × r* array, we find by Lemma6.6.7that as soon *D ≫ϵ*1, all the lowest common multiple products (6.6.6) divide

Y *m d/m*Y Y*r* 1*,...,bi,h·* (*i −* 1)*D* + *smD/d* + *ϵBD,* (6.6.12) *i*=1 *s*=1 *h*=1

where the constant *B* := *m ·* max*i,h{bi,h}*. By the prime number theorem, the lowest common multiple cap (6.6.12) evalu- ates in the *D →∞* asymptotic to   X *m d/m*X X*r* exp  *bi,h·* (*i −* 1)*D* + *smD/d* + *O*(*ϵD*)  *i*=1 *s*=1 *h*=1   X *m d/m*X = exp *mD σi·* (*i −* 1)*/m* + *s/d* + *O*(*ϵdD*) *i*=1 *s*=1 (6.6.13)

X *m*Z*i/m* !

= exp *α σi*2*tdt* + *O*(*ϵα*) + *od→∞*(*α*) *i*=1 (*i−*1)*/m*

= exp *ατ* *♭*

(b) + *O*(*ϵα*) + *od→∞,ϵ→*0(*α*)*,*
recalling our definition (6.2.10) of the vanishing order parameter *α* = *mdD/*2.

Remark 6.6.14. The statement of Lemma6.6.7ceases to be true if the con- dition (6.6.8) is relaxed P to an arbitrary monotonic 0 *≤ c₁ ≤ ··· ≤ cm*. Thus, *♭* <u>1</u> *m* with *τ* (b) = *m*2*i*=1 (2*i −* 1)*σi*as the definition in (6.0.4), the proof of the theo- rem would no longer hold if we relaxed the crude capping (6.0.3) of our denominator types to an arbitrary matrix b having columns with nondecreasing components. *△*

Remark 6.6.15. Unlike for the archimedean growth estimate in § 6.5.15, our computation here ignored the uniform distribution constraint k *∈ D · Pϵd*inside the trivial estimate k *∈* [0*,D*] *d*. This was how the growth rate *τ* *♭* was defined, not to take account of the distribution of the exponents k of the auxiliary polynomials; for this definition, it is an exact computation. In contrast, it was crucial for the horizontal integration idea to exploit the uniformly distributed components of the *≺*-leading x = 0 exponent n *∈* (*m* + *δ*)*D·Pϵd*. In principle (or in practice), upon calculating a denominator rate still more involved than the term Den*N*(b*,ϵ,d,ε*) in Theorem8.0.1, one could formulate a version of Theorem6.0.2in which *τ*(b; e) is formally refined to a complicated limit- ing formula that does also takes account of the uniform components restriction on the exponent vectors k *∈* [0*,D*] *d* in the make-up of the auxiliary function (6.2.8); and where denominator shapes still finer than our template form (7.0.1) could be

considered. The denominators in Remark10.2.3, and similar forms involving prod- ucts of binomial coefficients or products of primes from restricted intervals, are the typical example to have in mind for prospective applications; for deeper studies and more complicated examples, cf. [Vio04,RV96,Sor16,Zud14,DZ14]. In the situa- tion of our application to our main TheoremA, we did not succeed in making any (non-negligible) use of the uniformly distributed k for handling the more restricted denominator types of Remark10.2.3. *△*

6.6.16. *The τ*
#

(e) *piece.* To estimate the denominator surplus from the extra in-
tegration denominators *n* e, we will separately (as an upper bound) multiply the principal denominators cap (6.6.12) by the lowest common denominator of all the possible x n coefficients *β ∈* Q *×* of all possible products

*x* *k* 1 1 *··· x* *k* *d* *d* *· gπ*(1)(*x₁*)*··· gπ*(*d*)(*xd*) *∈* QJxK*,*

across all possible k *∈ D · Pϵd*, some arbitrary permutation *π ∈ Sd*, and, for each *i ∈{*1*,...,m}*, arbitrary formal functions

M *∞* <u>x</u> *n* *g* 1+(*i−*1)*d/m*(*x*)*,...,gid/m*(*x*) *∈e* *i*

Z*.* (6.6.17)
*n*=0 *n*

This multiplies separate local estimations of the highest possible power of a denom- inator at every prime *p*. Consider *ξ ∈* [0*,m*] the parameter of the definition (6.0.5). We estimate differently the cases *p ≤ ξD* and *p > ξD*. Firstly we collect two basic standard facts, the first of which is a version of the prime number theorem, and the second, an immediate consequence:

(a) *The product of the primes p ≤ n is asymptotic to* exp(*n* + *o*(*n*))*.*
(b) *The product*
*√* *of the proper prime powers p* *a* *≤ n,a ≥* 2*, is bounded by* exp (*O*( *n*) = exp(*o*(*n*))*.*

## Together, they imply:

(c) *The lowest common multiple* [1*,...,n*] = exp(*n* + *o*(*n*))*.*
These properties prove that for the x n coefficient denominator of the “generic” P*m* *⌊d*(*i*=1*ei*)*/m⌋ k*1*kd* [1*,...,ξD*] *· x₁ ··· x* *d* *· gπ*(1)(*x₁*)*··· gπ*(*d*)(*xd*) *∈* QJxK*,* (6.6.18)

we have:

(i)the totality of the primes *p ≤ ξD* add only a negligible exp(*o*(*ξD*)) = exp(*o*(*α*)) factor to the denominators of (6.6.18); (ii)the clearing factor
*m* !! P*m*X *⌊d*(*i*=1*ei*)*/m⌋* [1*,...,ξD*] = exp *ξdD ei/m* + *o*(*α*) *i*=1 X *m* !!

= exp *ξ ei·* 2*α/m²* + *o*(*α*)*.* *i*=1

It is clear then that, up to an exp(*od→∞,ϵ→*0(*α*)) factor, the lowest common denom- inator of all the x n coefficients of all the formal expressions (6.6.18), as the *hj*(*x*)

range over (6.6.17), n ranges over (*m* + *δ*)*D·Pϵd*, and k ranges over *D·Pϵd*, is a divisor of the lowest common denominator of all formal expressions

*∞* <u>[1,...,ξD]</u>*d d* max (*e*) max (*e*) *,* n *∈* (*m* + *δ*)*D·Pϵ,* k *∈D·Pϵ*; (*n₁ − k₁*)*i i···*(*nd− kd*)*i i*

and that, again up to an exp(*od→∞,ϵ→*0(*α*)) factor, this is a divisor²⁴ of

Y *d*Y *p* max*i* (*ei*)

*.* (6.6.19)
*j*=1 primes *p>ξD*: *p* divides some positive integer in [*mD*(*j/d*)*−D,mD*(*j/d*)]

By Lemma5.0.4, if *m*(*j/d*) *>* 1, the inner product in (6.6.19) is asymptotic to the exponential of   *⌊*(*m*(*j/d*)*−* X

1)*/*max(1*,ξ*)*⌋*
max*eiD*  1*/h* *i* *h*=1 <u>m(j/d)</u> + max*eiD*max *− ξ,*0 + *o*(*D*)*.* *i ⌊*(*m*(*j/d*) + max(0*,ξ −* 1))*/*max(1*,ξ*)*⌋*

In the case *m*(*j/d*) *≤* 1, the inner product in (6.6.19) is asymptotic to the expo- nential of

max*eiD*max*{*0*,m*(*j/d*) *− ξ}* + *o*(*D*)*.* *i*

Hence, recollecting our Definition6.0.1of the integrated LCM cost function *Iu* *v*

(*w*),
we find that as *d → ∞*, so that the discrete variable *t* := *m*(*j/d*) converges to the continuous Lebesgue measure of the segment [0*,m*], the horizontal integration computes the asymptotic full denominator product (6.6.19) to the following, up to an exp(*od→∞,ϵ→*0(*α*)) factor:

exp (*dD/m*) max*ei· Iξm*(*ξ*) + *od→∞,ϵ→*0(*dD*) *i* (6.6.20) = exp (2*α/m²*) max*ei· Iξm*(*ξ*) + *od→∞,ϵ→*0(*α*)*.* *i*

All in all, we obtain for any *ξ ∈* [0*,m*] the upper estimate

X *m* !!

exp (2*α/m²*) *· ξ ei*+ max *ei· Iξm*(*ξ*) + *o*(*α*) + *od→∞,ϵ→*0(*α*) 1*≤i≤m* *i*=1 (6.6.21) on the addition to the denominator from the *n* e factors in (6.0.9) in any leading order coefficient of our auxiliary function *F*(x) in Lemma6.2.6. *Our definition of the rate* exp *α · τ* *♯*

(e) + *o*(*α*) *is as the minimum of the total*
*added denominators estimate* (6.6.21) *over the parameter ξ ∈* [0*,m*]*.*

24Even upon including all k *∈* [0*,D*]*d*, that is once again ignoring the k *∈ Pϵd*constraint.

6.7. Proof of Theorem6.0.2. We combine the upper bound (6.5.27) on the leading x n coefficient *β ∈* Q
*×* with the added up upper estimates that we computed in § 6.6.2and § 6.6.16on the denominator den(*β*) *∈* N*>*0of that coefficient. The latter give: log *|β|≥−α · τ* *♭*

(b) + *τ* *♯*
(e) + *od→∞,ϵ→*0(*α*)*.* (6.7.1)
The former simplifies to: Z1 <u>α</u>*∗,γ ′l* log *|β|≤ ·* 2*t · gφ*(*t*)*dt − α*log *|φ* (0)*|* *m*0 X*l ′* (6.7.2) <u>α</u>2<u>|φk(0)|</u> + 2 *γk*log *′* + *od→∞,ϵ→*0(*α*)*.* *m |φ* *k−*1

(0)*|*
*k*=1 The combination of (6.7.1) and (6.7.2) sifts out in the *α →∞,d →∞,ϵ →* 0 limit to R P *′* 1 *∗* <u>1</u> *l* 2 <u>|φk(0)|</u> 0 2*t · gφ,γ*(*t*)*dt* + *m k*=1 *γk*log *|φ′k−*1(0)*|* *m ≤* *′ ♭ ♯* *,* (6.7.3) log *|φ* *l*

(0)*|− τ* (b) *− τ* (e)
which is precisely our claimed holonomy bound. □

*At this point, a reader primarily interested in the proof of TheoremsAandC* *can skip directly ahead to § 9on a first reading.*

6.8. Completion of the proof of Theorem2.8.4. In § 2.11, by a direct ap- plication of Theorem2.5.1, we already proved the property (*∗*) in Theorem2.8.4 towards the arithmetic characterization of the log²(1 *− x*) function. This was the case — the one of relevance to the sample application to Q-linear independence proofs that we gave in § 2.11.12— that the minimal order differential operator *L* has an essential singularity at the “fourth puncture” *x* = *δ* from the statement of the theorem. With the feature of the multiple maps *φ* in Theorem6.0.2, we can now complete the proof of the full Theorem2.8.4by handling the case that *x* = *δ* is at most an apparent singularity of *L*. *Proof of Theorem2.8.4.* From the discussion in § 2.11, as the setup of the theorem-
under-proof implies that our type [1*,...,n*][1*,...,n/*2] formal function *f* (*x*) *∈* QJ*x*K
<u>8(z+z³)</u> *′* has a meromorphic pullback under *φ*(*z*) := (1+*z*)4, where already *|φ* (0)*|* = 8 *>* *τ* = 3*/*2, we certainly get the existence of a minimal-order nonzero linear differential operator *L* over Q(*x*) satisfying *L*(*f*) = 0. It remained to cover the case that the linear ODE *L*(*F*) = 0 has a full set of *meromorphic* solutions in a neighborhood of *x* = *δ*. Upon multiplying by a nonzero polynomial *Q ∈* C[*x*] ∖*{*0*}* to clear up the possible meromorphic poles, this is equivalent to the assumption that the holomor- phic function germ *Q*(*x*)*f* (*x*) *∈* CJ*x*K is analytically continuable as a *holomorphic* function along all paths in P¹ ∖ *{*0*,*1*, ∞}*. By Proposition2.9.3, this condition in turn furnishes a meromorphic pullback *φ* *∗* *f* = (*φ* *∗* (*Qf*)) */φ* *∗* *Q ∈M*(D) under all holomorphic mappings *φ* : D *→* C ∖ *{*1*}* subject to *φ* *−*1

(0) = *{*0*}*.
The reason that the previous argument breaks down in this case is that, in the absence of the fourth singularity *δ /∈{*0*,*1*,*2*, ∞}*, there is no longer a reason for the Q(*x*)-linear independence of *f* (*x/*(*x −* 1)) from the four other functions in (2.11.10), and we only have *m* = 4 with the functions

*f₁*(*x*) := 1*, f₂*(*x*) := log(1 *− x*)*, f₃*(*x*) := log²(1 *− x*)*, f₄*(*x*) := *f* (*x*)*,* (6.8.1)

and the choice of denominators type given by <u>1</u> 2 b₀ and e = 0 of Example6.0.20. On the other hand, the absence of *δ* spares us the trouble to have the analytic mapping *φ* to necessarily cover the value *δ* only once, and we can take a completely arbitrary *φ* : D *→* C ∖ *{*1*}* subject only to *φ* *−*1

(0) = *{*0*}*.
Suppose for the contradiction that there exists a fourth Q(*x*)-linearly indepen-
dent function *f* (*x*) in (6.8.1) still of the type [1*,...,n/*2][1*,...,n*], and therefore
completing the combined type 2 <u>1</u> b₀ from Example6.0.20. With *S* = *T* = *∅* and *H* taken as the four-dimensional Q(*x*)-linear span of (6.8.1), we use the sym- metrization dictionary *φY* (2)⇝ *φY*0(2)described in Basic Remark9.0.20in the section § 9on the *y* := *x* + *x/*(*x −* 1) = *x²/*(*x −* 1) descent, with technical details given by Lemma9.0.3(on the algebraic and arithmetic sides) and Lemma9.0.13 (on the analytic side). Explicitly, using the involution *w*(*x*) := *x/*(*x −* 1) and the symmetrization coordinate *y* := *x* + *w*(*x*) = *xw*(*x*) = *x²/*(*x −* 1), we have for *H* *w*=1 the four-dimensional Q(*y*)-vector space of the denominator type de- noted b₀ in Example6.0.20, with e = 0 (no added integrations), and spanned p*√* <u>y</u> *√* <u>y</u> 2 by 1, *y*(4 *− y*) arcsin 2, arcsin 2, and the symmetrizations of *f* (*x*). In the

notation of Basic Remark9.0.20, where in particular *h* = *λ²/*(*λ −*1) = *−*256*q* +*···* denotes a hauptmodul (9.0.1) of *Y₀*(2) written out in the coordinate *q* := *e²* *πiτ*, we select for our ambiance the analytic mapping

## φY0(2):= h ◦ Gob(1/2,10,3) ∈O(D), (6.8.2)

where Gob(1*/*2*,*10*,*3) : D*,→* D is the domain described in § A.2. LemmaA.2.2 computes *|*Gob *′* (1*/*2*,*10*,*3)(0)*|* = 198*/*505 for the conformal radius of this domain, giving

*′Y*<u>198</u> *|φ* 0

(2)(0)*|* = 256 *·* = exp (4*.*608886*...*) (6.8.3)
505 for the conformal size of our ambient analytic map. It is usefully large in comparison to the denominators growth rate *τ*(b₀) = 21*/*8 = 2*.*625 from Example6.0.20. Here Corollary9.0.19, as interpreted by Basic Remark9.0.20and once again using a suitable polynomial multiplier *Q ∈* C[*y*] ∖ *{*0*}* to clear all the possible meromorphic poles, proves that our choice (6.8.2) resolves analytically the four- dimensional holonomic Q(*y*)-module *H* *w*=1 :

dimQ(*y*)*H* *w*=1 = 4*, φ* *∗* *Y* 0

(2)*H* *w*=1 *⊂M*(D)*.* (6.8.4)
This is all conditional on the supposed falsity of the theorem under proof. It is to this Q(*y*) situation that we apply Theorem6.0.2, with *m* := 4 and the following choices of the intermediate maps *φk*and division parameters *γk*:

*l* := 2; *γ₁* := 3*/*5*,γ₂* := 2;

*φ₀*(*z*) := *φY*0(2)*e* *−*5 *z,*

*−*1*/*2 (6.8.5) *φ₁*(*z*) := *φY*0(2)*e z,*

## φ₂(z) := φY0(2)(z).

Mathematica then yields a holonomy quotient (6.0.10) of slightly under *<* 3*.*9, which is the desired contradiction to complete the proof of the Q(*x*)-linear independence of the four original functions (6.8.1).

h i Finally, the integral refinement over Q *x,* *x* <u>1</u> *,* 1*−* <u>1</u> *x* follows at this point from the Hermite–Lindemann–Weierstrass and Mahler theorems in transcendence, h ex-i actly as in the proof of Theorem2.7.2; and then the upgrade from Q *x,* *x* <u>1</u> *,* 1*−* <u>1</u> *x* h i to Q *x,* 1*−* <u>1</u> *x*
follows from our strict [1*,...,n*][1*,...,n/*2] denominators requirement
exactly as in point(ii)in the proof of Theorem2.7.2. □

Example 6.8.6. With *m* = 3 and the true functions

p *√* <u>y</u> *√* <u>y</u> 2 1*, y*(4 *− y*) arcsin*,* arcsin 2 2

now using the type   0 0  <u>7</u> b =  0 2*,* e = (0*,*0*,*0)*, τ*(b; e) =*,* 3 1 2

a short numerical experimentation, which we have not attempted to make rigorous, suggests that for *l* = 2 (two division points) and maps of the form

*φY*0(2)(*z*) := *h*(Gob(*r,e,f*)(*δz*))*, φk*(*z*) := *φY*0(2)(*γkz*)*, k* = 0*,*1*,*2*,*

the minimizing holonomy bound on the three functions should probably be attained at (for example) about the choice

(*r,e,f*) *≈* (0*.*55*, ∞,*5); (*γ₁,γ₂*) *≈* (0*.*19*,*0*.*65)*,*

(*r₀,r₁*) *≈ e* *−*4*.*3 *,e* *−*0*.*76 *, δ ≈* 0*.*77*,*

with holonomy quotient value (6.0.10) being at *≈* 3*.*239. *△*

7. Convexity in Bost’s slopes method
We begin with the following clean refinement of Theorem2.5.1, which finally we prove in this section by a single variable method based on [BC22, § 5]. This simple result by itself suffices for our application to TheoremsAandC, although (in the case of the former) only by the narrowest of margins. The tenor of this section, whose main results are stated in § 7.1after a short introduction, is what we are calling the *convexity input* that leads up to sharpened holonomy bounds. The im- provements are usually fairly small, but they are significant enough to comfortably pass the numerical margin in the requisite numeric in the proof of TheoremA, and thereby make fully convincing the Arakelov theory path to the irrationality proof of *L*(2*,χ−*3).

Theorem 7.0.1. *With the same standing assumptions of Theorem6.0.2, consider a* *holomorphic mapping φ* : (D*,*0) *→* (C*,*0) *with derivative (conformal size) satisfying* *the condition* log *|φ* *′*

(0)*| >* max*{σm,τ*(b; e)*}.* (7.0.2)
*Suppose there exists an m-tuple f₁,...,fm∈* QJ*x*K *of* Q(*x*)*-linearly independent* *formal functions with denominator types of the form*

X *∞* <u>x</u> *n* *f* *i*

(*x*) = *ai,*0+ *ai,n*
*e* *i* *, ai,n∈* Z*,* *n*=1
*n* [1*,...,bi,*1*· n*]*···* [1*,...,bi,r· n*]

*such that fi*(*φ*(*z*)) *∈* CJ*z*K *is the germ of a meromorphic function on |z| <* 1 *for all* *i* = 1*,...,m. Then* RR <u>T2</u> <u>log |φ(z) − φ(w)| µHaar(z)µHaar(w)</u> *m ≤* *′*

*.* (7.0.3)
log *|φ* (0)*|− τ*(b; e) *In particular, the formal functions f₁,...,fmare holonomic.* *If moreover all functions fiare* a priori *assumed to be holonomic, the condi-* *tion* (7.0.2) *can be relaxed to |φ* *′*

(0)*| > e* *τ*(b;e)
*.*

When e = 0, then (as previously noted after the statement of Theorem6.0.2) *τ*(b; e) coincides with the *τ*(b) of Theorem2.5.1. Hence Theorem2.5.1is an im- mediate corollary of Theorem7.0.1. As discussed in § 2.1, the b = 0, e = 0 case of ZJ*x*K functions was established by Bost and Charles [BC22, Corollary 8.3.5]. Charles explained to us that their method can be modified to take denominators into account and obtain the following weaker form²⁵ of (7.0.3) for a starting bound: RR <u>T2</u> <u>log |φ(z) − φ(w)| µHaar(z)µHaar(w)</u> *m ≤* *′*

*.* (7.0.4)
log *|φ* (0)*|−* (*σm*+ max₁*≤i≤mei*) The basic idea of Theorem7.0.1is to use the same archimedean estimate as in [BC22], but incorporate into it a closer nonarchimedean evaluation height coun- terpart that, sufficiently for our purposes in the paper, improves the denominator of the initial bound (7.0.4). Remarkably, despite two seemingly rather different methods being used (the concentration of measure method exploiting multivariable approximations in § 6, and a single variable evaluation heights scheme in the present section), the final denominator term is exactly the same in both Theorems6.0.2 and all the results in the present section. The measure concentration method is nevertheless theoretically more precise in the general denominators aspect, even though no difference is made to any case of relevance to this paper. In the next section § 8, we formulate the most precise of our holonomy bounds by blending together the measure concentration feature of § 6with the Bost–Charles feature of the present § 7. For the present section and the next, we use Bost’s slopes inequality in Arakelov theory. A practically equivalent framework would be the elementary dynamic box principle of § B; we stick to the former choice for variety in our paper, and because the archimedean evaluation height estimate requires in any event the appeal to some relatively deep theorems in Arakelov theory. We hope that the elementary evaluation heights arrangement in § Bcould nevertheless be helpful to some readers as an introduction to the tenor of the more elaborate method (due to Bost) that we take up here. We also note that one can more intrinsically formulate the proof of (7.0.3) in terms of Bost’s theta invariants *h⁰θ*and *h¹θ*as in [Bos20,BC22]. The latter pursue the concept of absolute dimension for the “space of global sections” of a (countably) infinite-dimensional Hermitian vector bundle over an arithmetic curve, under the traditional analogy between number fields and algebraic curves over finite ground fields. We do not pursue this approach here as the subsequent “convexity improve- ments” of the archimedean growth term in (7.0.3) seem to be more of an analytic than a geometric nature.

25Conditional, as always, on the positivity of the denominator.

7.1. Improvements from convexity. In § B.3, the dynamic pigeonholing in- volves a certain upper bound (B.3.2) on the interval of possibilities for each Tay-
P*m* lor coefficient of a power series *F* (*x*) =*i*=1*Qi*(*x*)*fi*(*x*) *∈* QJ*x*K in the range of the auxiliary evaluation map, given all previous coefficients of that power series. This upper bound is the result of estimating a Cauchy contour integrand (B.3.1) over T to express the *z* *n* coefficient of the *x* = *φ*(*z*) pullback of an element of

(*n*) *n*
*ψDED ⊂ x ·*QJ*x*K. As in Theorem6.0.2, there is no particular reason to stick to a single fixed analytic map *φ* for each filtration layer *n* in this set of analytic estimates. Notably, depending on *n/D*, the ambient map *φ*, and the choice of Eu- clidean metric structure in the evaluation module *ED* (cf. § 7.2below), there is a certain optimal choice of an intermediate radius *r* = *r*(*n*) *∈* (0*,*1] for estimating this *n-th archimedean evaluation height* analytically via the pullback by *x* = *φ*(*r*(*n*)*z*); the only difference is that now, in the single-variable analysis, the integration pro- cedure over *n/D* is “vertical” along the vanishing order, rather than “horizontal” across variables. The choice of *r*(*n*) has a geometric significance with convex hulls; incidentally giving another nuance to the name *slopes method*. It aligns with the well-known fact that the Nevanlinna growth characteristic, and various cognate quantities, are convex increasing functions of the logarithm of the radius. In this section, we compute these optimal choices *r*(*n*) for two types of Euclidean metrics in the evaluation module: the *Bost–Charles metric* from [BC22], and an explicit family of *binomial metric weights λt* *r* +*µt* depending on three real parame- ters (*r,λ,µ*), which are better amenable to numerical computation and still tend in practice to return close-to-optimal bounds for the best triple (*r,λ,µ*). With either of these variations, the results of this section alone (which are independent of § 4 and § 6, see also § 1.3) lead to a proof of TheoremsAandC. We spell them out in § 7.1.1and § 7.1.12next, and prove them in § 7.4and § 7.5after preparations in § 7.2. Along the way, the proof of the more basic Theorem7.0.1appears in § 7.3. After that, in § 7.6, we discuss a further improvement that lines up with — and theoretically²⁶ strengthens — Theorem6.0.2of the previous section.

7.1.1. *The Bost–Charles characteristic.* Inspired by [BC22, § 5], we introduce a (doubled) Nevanlinna-type growth characteristic, sticking for simplicity to the case of relevance here of *holomorphic* (rather than meromorphic) disc maps D *→* C. Crucially for this approach, there turns out to be an interpretation of this growth characteristic as an arithmetic intersection number in the Bost–Charles theory. Definition 7.1.2. For a nonconstant holomorphic²⁷ mapping *φ* : D *→* C, define the *Bost–Charles characteristic function*
ZZ *T* b(*·,φ*) : (0*,*1] *→* R*, T*b(*r,φ*) := log *|φ*(*z*) *− φ*(*rw*)*| µ* Haar(*z*)*µ*Haar(*w*)*.* T² (7.1.3)

As with the usual Nevanlinna and Ahlfors–Shimizu characteristics, see [Nev70, § 3.3.5] or [BG06, Remark 13.3.8], we have:

Lemma 7.1.4. *The Bost–Charles characteristic T*b *is a convex increasing function* <u>of log r.</u>

26At least in all the cases that we encountered in practice; see Remark ?? 27In the general meromorphic case, which we will not consider here, a suitable polar counting term would have to be added.

*Proof.* The Poisson–Jensen formula allows the following rewriting of the double continuous integral *T*b(*r,φ*) as a single continuous integral of a discrete sum:   Z    X    *T* b(*r,φ*) = log *|φ*(*z*)*|* + log+*µ* Haar(*z*)*.* (7.1.5) <u>r</u>

T  *u∈*D *u*   *φ*(*u*)=*φ*(*z*)

We have substituted here *u* := *rw*. The lemma now follows upon remarking that the finite sum in the curly brackets is itself a convex increasing function of log *r* for each given *z ∈* T. □

We give two essentially equivalent formulations for the main theorem of this section.

Theorem 7.1.6. *Assume the same conditions and notation as in Theorem7.0.1.* *Let* 1 = *rl> rl−*1*> ··· > r₀ >* 0

*be a sequence of subradii, and consider the* slopes

<u>T</u> <u>b(r</u> <u>k</u> <u>,φ) − Tb(rk−1,φ)</u> *αk*:=*.* (7.1.7) log*rk−* log*rk−*1

*Assume that αl∈* [0*,m*]*. Then we have the following improvement over the bound* (7.0.3)*:* RR <u>1</u> P*l* <u>(T</u>b<u>(rk,φ)−T</u>b<u>(rk−1,φ))</u> 2 <u>T</u>2 <u>log |φ(z) − φ(w)| µ</u>Haar<u>(z)µ</u>Haar<u>(w) −</u> <u>m k=1 log rk−log rk−1</u> *m ≤* *′* *.* log *|φ* (0)*|− τ*(b; e) (7.1.8)

By Lemma7.1.4, the bound of Theorem7.1.6is only improved if one refines the sequence of subradii, subject to the inequality *αl≤ m* on the slopes. Thus, in the limit, we obtain a continuous version of this theorem (see Theorem7.1.10below). In our experience, the extra numerical saving obtained in the limit is negligible once one chooses just a few division points. Moreover, it seems more practical from a computational standpoint to compute bounds on specific values of *T*b(*r,φ*) rather than integrals in terms of this function. In order to formulate the continuous version of Theorem7.1.6, we firstly intro- duce the following positive increasing function²⁸ of *r ∈* (0*,*1]:

*A* b(*r,φ*) := *r T*b(*r,φ*)*,* (7.1.9) <u>d</u> *dr* whose notation mirrors the traditional covering spherical area function ZZ *′* 2 ZZ *◦*1 *|φ |* *∗d* *◦* *A*(*r,φ*) := 2 *dxdy* = *φ ω*FS=: *r T* (*r,φ*) *πD*(0*,r*)(1 + *|φ|*)*D*(0*,r*)*dr*

## of the Ahlfors–Shimizu theory.

28This is, in fact, a continuous function. We will not use this, and we do not give a proof of the *C*1property of *T*b(*r,φ*). For the abstract purpose (not used elsewhere in our paper, neither) of making an *almost everywhere* sense of the *d/dr* derivative in (7.1.9) and the *r ∈* [0*,*1] Riemann integral in (7.1.11), it suffices to appeal to Lebesgue’s theorem that a monotone function [0*,*1] *→* R is differentiable almost everywhere.

Now by interpreting the numerator of equation (7.1.8) as a Riemann sum, in the limit (under the assumption *A*b(*r,φ*) *≤ A*b(1*,φ*) *≤ m* for *r ≤* 1) we obtain the following:

Theorem 7.1.10. *Assume the same conditions and notation as in Theorem7.0.1.* *Assume that A*b(1*,φ*) *≤ m. Then* RR <u>1</u> R₁ 2 <u>dr</u> T2 log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) *−* *m* 0 *A* b(*r,φ*) *r* *m ≤* *′* log *|φ* (0)*|− τ*(b; e) R R₁ *dr* 1 R₁ 2 *dr* (7.1.11) <u>T</u> <u>log |φ| µHaar+</u> <u>0</u> <u>A</u> b<u>(r,φ)</u> <u>r</u> <u>−</u> <u>m 0</u> <u>A</u> b<u>(r,φ)</u> <u>r</u> = *′* *.* log *|φ* (0)*|− τ*(b; e)

A further improvement is given in Theorem7.6.4by using a (heuristically speak- ing) optimal choice of the Euclidean metric in the evaluation module *ED*.

7.1.12. *Binomial metrics.* As in Theorem6.0.2, the set of analytic maps *φn*used to estimate the *n*
th archimedean evaluation height does not need to be of the particular form *φn*(*z*) = *φ*(*r*(*n*)*z*). We include here one more elementary and fully explicit bound using *l* + 1 = 2 knots with *φ₀*(*z*) = *Rz* and *φ₁*(*z*) = *φ*(*z*), but — unlike with § 7.1.1— taking a family of metrics independent of the map *φ*. On the space of real auxiliary polynomials *ED ⊗*ZR = R[*x*]*<D*, the metric can be described *k D−*1 *k* as diagonalizing the monomials basis *x* *k*=0 and giving the weights *∥x ∥* := exp (*λD*(*k/D*) *r* + *µk*). The bound works out to the following explicit form, in which the triple of *binomial metric weights {r,λ,µ}* is to be optimized. Unlike for all our other holonomy bounds in this section § 7and the next § 8, the proof of this theorem does not require any of the results from [BC22].

Theorem 7.1.13. *Assumptions and notation as in Theorem7.0.1. We further* *assume that f₁,...,fm∈* QJ*x*K *are all convergent on the complex disc |x| < R. For* *r ∈* R*>*1*,λ ∈* R*>*0*,µ ∈* R*, set* ( *r/*(*r−*1) ) max*{*0*,x − µ}* Γ(*x*;*r,λ,µ*) := min (*r −* 1) *r* 1*/*(*r−*1) *,*max*{*(*r −* 1)*λ,x − λ − µ},* (*r λ*) Z *T* (*φ*;*r,λ,µ*) := Γ(log *|φ*(*z*)*|*;*r,λ,µ*) *µ*Haar(*z*)*,* T <u>λ µ</u> *Tr,λ,µ*(*φ*) := + + *T* (*φ*;*r,λ,µ*)*,* *r* + 1 2 () 1*/*(*r−*1) <u>max{0,log R − µ}</u> *χ₀* := min 1*,.* *λr*

*Suppose that µ ≤* log *R <* log *|φ* *′*

(0)*| and*
<u>T (φ;r,λ,µ) − Γ(logR;r,λ,µ)</u> *χ₀ ≤ χ₁* := *′* *≤ m, χ₀ <* 1*.* log *|φ* (0)*|−* log*R*

*Then* 2 1 2 *|φ R* *′*

(0)*|* 2 1 1+1)
2*Tr,λ,µ*(*φ*) *−* *m* 2 *χ₁* log + *χ₀*Γ(log*R*;*r,λ,µ*) *− χ₀*(log *R − µ*) 2 *−* *r*(*r* *m ≤* *′* *.* log *|φ* (0)*|− τ*(b; e) (7.1.14)

The extra assumption in this theorem concerning the inequalities among log *R*, *µ*, log *|φ* *′*

(0)*|*, *m*, *χ₁*, *χ₀* can be bypassed in the proof that follows to get, on a case-
by-case basis, *some* bound on *m* in every case. We pick these particular conditions as they are satisfied in our applications. See Example7.5.9. The function Γ(*x*;*r,λ,µ*) emerges as the *Legendre transform* [Ell06, § VI] of the binomial metric weight function *λt* *r* + *µt*. This basic explicit computation is the content of our next lemma.

Lemma 7.1.15. *For arbitrary r ∈* R*>*1*,λ ∈* R*>*0*,µ ∈* R*, and x ∈* R*, we have*

max *{tx − λt* *r* *− µt}* = Γ(*x*;*r,λ,µ*)*.* 0*≤t≤*1

*Therefore,* Z *T* (*φ*;*r,λ,µ*) = max *{t*log *|φ*(*z*)*|− λt* *r* *− µt} µ*Haar(*z*)*.* T 0*≤t≤*1

*Proof.* The proof is a direct computation. Set *F* (*t*) := *xt − λt* *r* *− µt*, regarding *x,λ*, and *µ* as fixed. Then *F* *′*

(*t*) = *x − rλt*
*r−*1 *− µ*, and so *F* admits a critical point in *t ∈* R*≥*0if and only if *x − µ ≥* 0, in which case the unique such critical point is 1*/*(*r−*1) <u>x − µ</u> *t₀* :=*.* *rλ*

Therefore    *F*(0) = 0 if *x − µ ≤* 0 <u>(x−µ)</u> *r/*(*r−*1) max *F* (*t*) = *F* (*t₀*) = (*r −* 1) (*rrλ*)1*/*(*r−*1) if 0 *≤ x − µ ≤ λr .* 0*≤t≤*1   *F*(1) = *x − λ − µ* if *x − µ ≥ λr*

This is why we defined Γ(*x*;*r,λ,µ*) the way we did in the statement of Theo- rem7.1.13. □

7.2. A brief review of Bost’s slopes method. We review Bost’s slopes method and related background material from Arakelov theory. The main references are [Bos01, §§4.1, 4.2] and [Bos20, Chapter 1]. For simplicity, we only recall the theory over Q as that is sufficient for our applications. Everything in this section holds verbatim for any number field, see [CDT24] and Remark8.2.42.
7.2.1. *Hermitian vector bundles on* Spec Z*.* Definition 7.2.2. A *Euclidean lattice* is a pair *E* = (*E, ∥·∥*) made of a finite rank free Z-module *E* and a Euclidean norm *∥·∥* on the vector space *E*R. In other words: *∥·∥* 2
is a positive definite quadratic form on *E*R:= *E ⊗*ZR.

In Arakelov geometry, this coincides with the notion of a Hermitian vector bundle on Spec Z. We thus use the notion of the *arithmetic degree* defined as the negative of the logarithm of the covolume of the Euclidean lattice:

deg d *E* := *−*log covol(*E, ∥·∥*) = *−* log det *⟨e* *i* *,ej⟩* *i,j*=1

*.* (7.2.3)
<u>1</u> *r* 2 Here, *r* := rank*E*, <u>1</u>2 2 2 *⟨e,f ⟩* := *∥e* + *f ∥ −∥e∥ −∥f ∥*

p is the associated inner product giving the quadratic form *∥e∥* = *⟨e,e⟩*, and *e₁,...,er*is any Z-module basis of *E*.

Let *M*Qdenote the equivalence classes (*places*) of absolute values Q *→* [0*, ∞*). At the place *v ∈ M*Q, we select the representative absolute value *|·|v*with the usual normalizations: *|·|∞*is the usual absolute value for the archimedean place Q *∞∈ M*Q, and *|p|p*= 1*/p* for the *p*-adic place *p ∈ M*Q. Thus*v∈M* Q *|x|v*= 1 for all *x ∈* Q *×*. Let *M*Q fin := *M*Q∖ *{∞}* denote the set of all finite places of Q, which is identified with the set of rational primes. Along with the quadratic form *∥·∥* on *E*R, it is convenient to consider the *p*-adic norms *∥·∥p*defined on *E*Q*p*by

X*r* *c* *i* *e* *i*:= max *|ci|p.* *p* 1*≤i≤r* *i*=1

Note that *∥·∥p*is independent of the choice of the basis *e₁,...,er*of *E*: more intrinsically, we have *p* Z for the value group of *∥·∥p*, with *∥w∥p*= *p* *−n* if and only if *w ∈E⊗*Z*p* *n* Z*p*and *w /∈E⊗*Z*p* *n*+1 Z*p*. Thus the Euclidean structure combines with the integral lattice structure *E* of the Q-vector space *E*Q:= *E ⊗*ZQ to define an adelic metric (*E*Q*,* (*∥·∥v*)*v∈M*Q). Conversely, we can recover the lattice *E⊂E*Q*⊂ E*Ras the *w ∈ E*Qdefined by the simultaneous conditions *∥w∥p≤* 1 for all primes *p*. In these notations, the arithmetic degree formula (7.2.3) takes the following adelic form:

<u>1</u> *r*X X *r* deg d *E* = *−* log det *⟨v* *i* *,vj⟩* *i,j*=1 *−* log *∥vi∥p,* 2 fin*i*=1 *p∈M*Q

where *{v₁,...,vr}* is any Q-basis of *E*Q. Given two Euclidean lattices *E, F*, let *E⊕F* denote *E⊕F* equipped with the norm given by the orthogonal direct sum of the norms on the subspaces *E*Rand *F*R. By definition, we have

deg ( d *E⊕F*) = deg ( d *E*) + deg ( d *F*)*.* (7.2.4)

7.2.5. *Slopes of Euclidean lattices and heights of morphisms.* Definition 7.2.6. The *slope µ*b(*E*) of a Euclidean lattice *E* = (*E, ∥·∥*) is defined as
<u>deg</u> <u>d E</u> *µ*b(*E*) := *∈* R*.* rank*E* The *maximal slope* of *E* is defined as

*µ*bmax(*E*) := sup *µ*b(*F*)*,* 0⊊*F ⊆E*

where *F* runs through all nonzero Z-submodules of *E* and *F* denotes the induced Euclidean lattice of *F* equipped with the quadratic form obtained from restricting *∥·∥* to *F*R.

The following lemma follows from the definition.

Lemma 7.2.7. *Let E, F be two Euclidean lattices. Let E ⊗ F denote E ⊗*Z*F* *equipped with the tensor norm. Then we have*

## µb(E⊗F) = µb(E) + µb(F).

*Proof.* See, for instance, [Che09, Lemma 2.3], which we briefly summarize here. By definition of the arithmetic degree, we have deg ( d *E*) = deg ( d *∧* rank*E*

*E*), and for any
two rank 1 Euclidean lattices *L₁, L₂*, we have deg ( d *L₁ ⊗ L₂*) = deg ( d *L₁*) + deg ( d *L₂*). Note that

*∧* rank *E⊗F* (*E⊗F*) *∼*= (*∧* rank*E*

*E*) *⊗*rank*F* *⊗* (*∧*
rank*F*

*F*) *⊗*rank*E* *.*
Thus deg ( d *E⊗F*) = (rank*F*) deg ( d *E*) + (rank*E*) deg ( d *F*)*,*

completing the proof of the lemma. □

Consider two Euclidean lattices *E* = (*E, ∥·∥E*) and *F* = (*F, ∥·∥F*) and an *injective* homomorphism *ψ* : *E*Q*,→ F*<u>Q</u>. If *ψ* sends the Euclidean lattice *E* isometrically into a sublattice of *F*, then *µ*b(*E*) *≤ µ*bmax(<u>F</u>) by the definition of the maximal slope. In general, the slope of the source lattice *E* can be upper-estimated in terms of the maximal slope of the range lattice *F* and the *height* of the homomorphism *ψ*.

Definition 7.2.8. The *local v-adic height* (at a place *v ∈ M*Q) of the monomor- phism *ψ* is defined as the logarithm of the norm of the induced monomorphism

## EQv, ∥·∥E,v,→ FQv, ∥·∥F,v

## of normed Qv-vector spaces:

<u>∥ψ(e)∥F,v∥ψ(e)∥F,v</u> *hv*(*ψ*) := sup log = sup log*.* *e∈E*Q*v*∖*{*0*}∥e∥E,v e∈E*∖*{*0*}∥e∥E,v*

The *global height* of *ψ* is the sum of the local *v*-adic heights over all places *v ∈ M*Q: X *h*(*ψ*) := *hv*(*ψ*)*.* *v∈M*Q

The tautological inequality *µ*b(*E*) *≤ µ*bmax(*F*) for the isometric injections *E ,→ F* then generalizes to arbitrary monomorphisms *ψ* : *E*Q*,→ F*Q, in the following way.

Lemma 7.2.9 ([Bos01], Prop. 4.5). *For every monomorphism*

## ψ : EQ,→ FQ

*of the induced* Q*-vector spaces of the Euclidean lattices E and F, we have*

## µb(E) ≤ µbmax(F) + h(ψ). (7.2.10)

7.2.11. *Bost’s slopes inequality.* For filtered Euclidean lattices, the slopes inequal- ity (7.2.10) generalizes as follows. Let *F* be a free Z-module, which we no longer require to be of finite rank. We suppose that there is a filtration on *F*Q
- ** (0) (1) (2)
*F*Q: *F*Q= *F*Q*⊇ F*Q*⊇ F*Q*⊇···*

- ** (*n*) (*n*+1)
with finite-dimensional graded quotients Gr*n*(*F*Q) := *F*Q*/F*Qand such that *∞* (*i*) *∩n*=0*F*Q= *{*0*}*.

We consider *E,ψ* as in § 7.2.5. In particular, the linear monomorphism *ψ* : *E*Q*,→ F*Qinduces a filtration on *E*:

- ** (0) (1) (*n*) *−*1 (*n*)
*E* : *E* = *E ⊇ E ⊇··· ,* where *E* = *E ∩ ψ* (*F*Q)*.*

Note that since *E* is a finite rank free Z-module and *ψ* is injective, we have that Gr*n*(*E* *•* ) are finite rank free Z-modules and the above filtration stabilizes to *{*0*}* after finitely many steps. Moreover, the restriction of *∥·∥E*to *E*

(*n*) gives *E*
(*n*) a
Euclidean lattice structure and the corresponding quotient metric on *E*

(*n*) */E* (*n*+1)
equipped it with a Euclidean lattice structure *E*(*n*)*/E*(*n*+1). We also assume that each graded quotient piece Gr*n*(*F*Q *•* ) is endowed with a Euclidean lattice structure. More precisely, for each *n*, we have a Euclidean lattice

*G*(*n*)= *G*

(*n*) *, ∥·∥G*(*n*)*,*
(*n*) (*n*) (*n*) (*n*)
where *G ⊂* Gr*n*(*F*Q) a Z-submodule such that *G*Q= Gr*n*(*F*Q). The map *ψ* induces a linear monomorphism between the graded quotients:

(*n*) *• •*
*ψD*: Gr*n*(*E*)Q*,→* Gr*n*(*F*Q) (7.2.12)

(*n*)
and its height <u>h(ψ</u>*D*) is defined using the above-mentioned Euclidean lattices struc- tures *E*(*n*)*/E*(*n*+1)and *G*(*n*).

Lemma 7.2.13 ([Bos01], Prop. 4.6). *In this situation,*

X *∞*h

(*n*) i
deg ( d *E*) *≤* rank (*E*(*n*)*/E*(*n*+1)) *µ*b max(*G*

(*n*)) + *h*(*ψ*
*D*)*.* (7.2.14)
*n*=0

*Note that the above sum is a finite sum since E*

(*N*) = 0 *for N ≫* 1*.*
7.3. The Bost–Charles bound. We follow [Bos20,BC22] with a slight modifi- cation to take denominators into account. We recall the setting of their work for our application. Consider *X* = P¹Zand the line bundle *L* := *O*(1) on *X*. We denote by *x* := *X₁/X₀* the coordinate of (an affine line in) P¹Z= Proj Z[*X₀,X₁*], and then for *D ∈* Z*>*0we follow the usual identifications *L* = *O*([0]) (here [0] denotes the divisor of the point *x* = 0) and Z[1*/x*]*≤D*= Γ(*X,L*
*⊗D* ).

7.3.1. *The Bost–Charles metric.* Following the ideas in [BC22, §§8.2, 8.3], using *φ* : (D*,*0) *→* (P¹(C)*,*0), we endow *L* = *O*(1) with the Hermitian metric *∥·∥*
*L* defined by   X <u>1</u> Y *∥*1(*y*)*∥* *L* := exp *−* log + = *|z|,* *−*1 *|z|* *z∈φ* (*y*) *z∈*D*,φ*(*z*)=*y*

where 1 = 1[0]is the canonical section (“constant function”) of *L* = *O*([0]) cor- responding to the divisor [0], and *y ∈* P¹(C). This Hermitian metric has *C* b∆

regularity in the sense of Bost–Charles (see [BC22<u>, §§</u>4.1.1, 4.2.1.2]). We shall de- note this Hermitian line bundle by *O*(1), or by *O*(1)*φ*if we wish to indicate the dependence on *φ*. We work in the framework of arithmetic intersection theory using such Hermitian line bundles and Arakelov divisors with *C* b∆ regularity in the sense of Bost–Charles [BC22, §4.5].

Remark 7.3.2. In [BC22], the Hermitian metric of § 7.3.1is given by the Arakelov divisor ([0]*,φ∗*log + *|z|* *−*1 ). More precisely, in the sense of [BC22, §6.2.1 using Example 4.3.1], we have the compactly supported Arakelov divisor ([0]*,*log + *|z|* *−*1 ) on the smooth formal-analytic (hereafter, f.-a.) arithmetic surface

*V* e(*φ*) := (Spf ZJ*x*K*,*(D*,*0)*,i* *φ*) *≃* over Z, where <u>x</u> *7→ φ* defines an isomorphism CJ*x*K *−→* CJ*z*K (here *z* denotes the coordinate on D, and we use the assumption that *φ* *′*

(0) *̸*= 0), and thus its compo-
sitional inverse induces an isomorphism *iφ*: Spf CJ*x*K *∼*= Db₀. See [Bos20, §10.6.1] or [BC22, §6.1.1] for the general definition of smooth f.-a. arithmetic surface over a number field, and § 6.4.1.1 in *loc. cit.* for this construction *V*e(*φ*), which also comes with a distinguished nonconstant regular function (*ι,φ*) : *V*e(*φ*) *→* A¹Zon the

f.-a. arithmetic surface; cf [BC22, §7.1.1.1]. Here, *ι* : Spf ZJ*x*K*,→* Spec Z[*x*] = A¹Z is the natural formal immersion. In the setting of [BC22, §7.2.1], the Arakelov divisor ([0]*,φ∗*(log
+ *|z|* *−*1 )) is the direct image of ([0]*,*log + *|z|* *−*1 ) by the morphism (*ι,φ*) : *V*e(*φ*) *→* A¹Z, where the pushforward map *φ∗*on Green functions is defined in [BC22, §3.4.2.1]. By [BC22, Corollary 4.4.2(ii)], this pushforward map preserves *C* b∆ regularity of Green functions, which is essential for having a well-behaved arith- metic intersection theory. The explicit formula of the Hermitian metric associated to *φ∗*(log + *|z|* *−*1 ) is given in [BC22, §5.1.2]. *△*

7.3.3. *Direct images and arithmetic Hilbert–Samuel.* Fix a smooth probability mea-
*√* sure *ν* on P¹(C), for instance the Fubini–Study form *ω*FS= 2 <u>−</u> *π* <u>1</u> (1+ <u>dz</u> *|* <u>∧</u> *z* <u>d</u> *|* 2 <u>z¯</u> ) 2; the choice of *ν* is immaterial to the proof. As in [BC22, § 6], the Hermitian metric on *L* com- bines with fiberwise integration over the manifold *X*(C) to define a Euclidean lattice structure on the Z-module Γ(*X,L* *⊗D* ). Explicitly, we norm *s ∈* Γ(*X,L* *⊗D* ) by sZ

*∥s∥* := *∥s∥* <u>2</u> *L* *ν.* *X*(C)

*⊗D* Following [BC22, § 6.1.2.2], we denote by Γ*L*2 *X,ν*; *L* this Euclidean lattice. Up to the integration metric weight <u>ν,</u> in <u>a</u> *D → ∞* asymptotic sense, this is essentially the zeroth direct image of *L* = *O*(1)*φ*under the structure morphism *V* e(*φ*) *→* Spec Z. As in [BC22, §8, Theorem 8.2.5], we can express the arithmetic Hilbert–Samuel formula on the arithmetic surface *X* = P¹Zinto the form

deg Γ d *L*2 *X,ν*; *L* = (*L· L*)*D²* + *o*(*D²*)*.* (7.3.4) *⊗D* <u>1</u> 2 When the Hermitian metric in *L* = *O*(1) is smooth, this formula is due to Zhang [Zha95, Theorem 1.4] with an additional input by Bost in comparing two Hermit- ian metrics in the proof of [Bos20, Theorem 10.3.2]. Zhang’s theorem is a refine- ment to (non-pointwise-strict) semipositive curvature (Chern form) *c₁*(*L, ∥·∥*) *≥* 0 of the work of Gillet–Soul´e [GS92] and Bismut–Vasserot [BV89]; see also Abbes– Bouche [AB95] for an outline of a more direct approach. Following the idea in [Bos99, §5] and [BC22, §§3–4] to separate the Green function into a smooth Green function and a *C* b∆ function, the same arithmetic Hilbert–Samuel formula holds for ample line bundles with *C* b∆ Hermitian metrics of pointwise non-negative Chern form (as defined in [BC22, § 4.2.1.2]), and so the formula is also valid in our setting.

In terms of *φ*, Bost and Charles [BC22, Theorem 5.4.1 and Proposition 5.4.2] provide the following formula for the self-intersection number: ZZ (*L· L*) = *O*(1)*φ· O*(1)*φ*= log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*) *µ*Haar(*w*) = *T*b(1*,φ*)*.* T² (7.3.5) We will review their computation in our mild generalization in Lemma7.4.5 further down.

*Proof of Theorem7.0.1.* Note that the choice of b is not unique; we may permute the columns of b without changing the form of the *fi*. Therefore, after a suitable permutation of the columns, we may assume *u₁ ≤ u₂ ≤ ... ≤ ur*. *We keep this* *convention for all the proofs in § 7.* For *D ∈* N, we take for our evaluation module the following free Z-module of rank *m*(*D* + 1):

M*r* *u* M *h*+1 <u>[1,...,ξD]</u> *e* *i* *ED* := *fi·* Z[1*/x*]*≤D,* (7.3.6) *i*=*u* +1
[1*,...,yh*+1*D*]*···* [1*,...,y Dr*]
*h*=0 *h*

where *u₀* := 0*,ur*+1:= *m*, *ξ ∈* [0*,m*] and *yh∈* [0*,bhm*] *⊂* R are auxiliary parameters to be optimized in the proof. Note that the indexing of *ED* in equation (7.3.6) differs slightly from the notation of § 2.13.1; the difference amounts to considering polynomials of degree *< D* rather than *≤ D*. We use this normalization — which asymptotically makes no difference and so is ultimately an aesthetic choice — so that we can talk below about sections of *L* *⊗D* rather than *L* *⊗*(*D−*1). To endow *ED* with a Euclidean norm, we take the orthogonal direct sum (7.3.6) of the lattices <u>[1,...,ξD]</u> *e* *i* *⊗D* Z[1*/x*]*≤D⊂* Γ *X,L* R *,*
[1*,...,yh*+1*D*]*···* [1*,...,yrD*]

with each of these summands inheriting the norm induced from *O*(1)*φ*= *L*. We shall denote this Euclidean lattice by *ED*. By (7.3.4) and (7.3.5), we have

||r||
|---|---|---|
|φ φ|h=1|h h|
|r||m|
|h=1|h h|i=1 i|

<u>m</u> X X *m* !!

deg d *ED* = *O*(1)*.O*(1) + *u y − ξ e* *iD²* + *o*(*D²*) 2 *i*=1 X X ! (7.3.7) <u>m</u> b(12 2 = *T,φ*) + *u y − ξ e D* + *o*(*D*)*.* 2

Let *X* denote *X*Q= P¹Q. We identify Spf QJ*x*K = *X*b₀ as the formal completion of *X* at its closed subscheme 0. This designates *fi*(*x*) *∈* Γ(*X*b₀*, OX*b 0 ), for *i* = 1*,...,m*. Let Γ(*X*b₀*, L* *⊗D* ) denote the global sections of *L* *⊗D* *|* *X* b 0; these get identified with Γ(*X*b₀*, L* *⊗D* ) = *x* *−D* QJxK =: *F*Q*.*

(Here, *x* *−D* QJxK denotes the Q-vector space generated by *x* *k*, where *k ≥ −D*.) Thus *fi*Γ(*X,L* *⊗D* ) *⊂* Γ(*X*b₀*, L* *⊗D* ), and we have the evaluation map

X *m* *ψD*: *ED ⊗*ZQ*,→ F*Q*,* (*Qi*)1*≤i≤m7→ fiQi,* (7.3.8) *i*=1

where *Qi∈* Γ(*X,L* *⊗D* )

Q. It is an injective homomorphism due to our assumed
Q(*x*)-linear independence of the formal functions *fi*(*x*). We filter *F* by the *x* = 0 vanishing order of the formal sections of *L* *⊗D* *|* *X* b 0 :

(0) (1) (*n*)
*F*Q= *F*Q*⊇ F*Q*⊇···⊇ F*Q*⊇··· .*

(*n*) *k−D* (*n*) (*n*+1)
Concretely, *F*Q= SpanQ*{x | k ≥ n}*. The graded piece *F*Q*/F*Qis a one dimensional Q-vector space generated by the image of *x* *n−D* under the quotient

(*n*) (*n*+1)
map. We take the Euclidean lattice structure on *F*Q*/F*Qgiven by the free rank one Z-module generated by the image of *x* *n−D* and the Euclidean norm with *∥x* *n−D* *∥* = 1. Note that these Euclidean lattice structures on graded piece are all induced from the free Z-module *F* = *x* *−D* ZJ*x*K and the Euclidean norm on *x* *−D* R[*x*] that has *{x* *n* *}* *n∈*Z*≥−D*for an orthonormal basis.

(*n*) *−*1 (*n*) (*n*)
As in § 7.2.11, we use *ED* := *ψDF*Q*∩ ED* to denote the preimage of *F*Q in *ED* under *ψD*. For each *n ∈* N, the evaluation map (7.3.8) induces an injective homomorphism

(*n*) (*n*) (*n*+1) (*n*) (*n*+1)
*ψD*: *ED /ED,→ F*Q*/F*Q*.*

(*n*) (*n*+1)
In particular, as in (3.1.4), we have rank *ED /ED ∈{*0*,*1*}*. Let

n o

(*n*) (*n*+1)
*VD* := *n ∈* N *|* rank *ED /ED* = 1*.*

We have #*VD* = rank *ED* = *m*(*D* + 1).

(*n*) (*n*)
We now provide upper bounds on the evaluation heights *h∞*(*ψD*) and *h*fin(*ψD*),

(n)P(n)
where *h*fin(*ψD*) :=*v∈M* Q*,v*∤*∞* *hv*(*ψD*). The archimedean evaluation height bound stems from the work of Bost and Bost–Charles:

(*n*) *′*
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *O*(1)*φ· O*(1)*φD* + *o*(*D*)*.* (7.3.9)

The proof details for our specific setting are in either § 7.4(Lemma7.4.1, special- izing to *r* = 1) or in § 8.2.11) (specializing to *d* = 1), where respectively we will need a refinement of this estimate to incorporate convexity and handle the high dimensional setup. For the original source we refer to the two paragraphs following Theorem 8.2.2 on page 127 in [BC22], which in turn summarize the relevant sec- tions of [Bos20]. The specific bound is essentially [Bos20, §10.5.5, Theorem 10.5.3, Corollary 10.5.4].

(*n*)
Next we estimate *h*fin(*ψD*). For each prime *p*, by the definition of *hp*, our task

(*n*) (*n*+1)
is to consider an arbitrary element (*Qi*)1*≤i≤m∈ ED* ∖ *ED*, and to provide an upper bound on log P *|cn|p*, where *cn*denotes the (leading order *n*) coefficient of *x* *n* *m n*
in*i*=1*fiQi*= *cnx* +*...*.
Recall the notation of the indices cutoffs *uj∈{*0*,*1*,...,m}*, for 1 *≤ j ≤ r*, from the statement of Theorem6.0.2. Let *hi*be the index in *{*0*,*1*,...,r}* defined by *uhi< i ≤ uhi*+1. The ultrametric triangle inequality for *|·|p*directly gives

<u>log |cn|p</u> log*p*      Y*hi*Y*r* <u>(n − k)</u> *e* *i*
*≤* max val*p* [1*,...,bj*(*n − k*)] *·* [1*,...,yjD*] + val*p*
*e* *i* 1*≤i≤m*  [1*,...,ξD*]  0*≤k≤*min*{n−*1*,D} j*=1 *j*=*hi*+1 X*r*<u>[max{n − D,1},...,n]</u> !

*≤* val*p*([1*,...,bh*max*{n,*(*yh/bh*)*D}*]) + max *ei*val*p.* 1*≤i≤m* [1*,...,ξD*] *h*=1 (7.3.10) Note that for *n¹* */*2
*< p ≤ ξD* we have val*p*([max*{n − D,*1*},...,n*]*/*[1*,...,ξD*]) *≤* 0.
Since all terms under the *p*-adic valuation in (7.3.10) are independent of *p*, the prime number theorem gives X*r*

(*n*)
*h*fin(*ψD*) *≤* log([1*,...,bh*max*{n,*(*yh/bh*)*D}*]) *h*=1 X + max *ei*val*p*([max*{n − D,*1*},...,n*]) log*p* + *o*(*n*) 1*≤i≤m* 1*/*2 *p>*max*{n,ξD}* X*r* *≤ bh*max*{n,*(*yh/bh*)*D}* *h*=1 X + max *ei*log*p* + *o*(*n* + *D*)*.* 1*≤i≤m* 1*/*2 *p>*max*{n,ξD},* *p|*[max*{n−D,*1*},...,n*]

By Lemma5.0.4, we have for *n ≥* max*{ξ,*1*}D*   *⌊*(*n/D−*1) X */*max(1*,ξ*)*⌋*

(*n*)
  *h*fin(*ψD*) *≤* max *eiD* 1*/j* 1*≤i≤m* *j*=1 ! + <u>n</u> (7.3.11) + + *− ξD* *⌊*(*n/D* + (*ξ −* 1))*/*max(1*,ξ*)*⌋*

X*r* + *bh*max*{n,*(*yh/bh*)*D}* + *o*(*n* + *D*); *h*=1 Again by Lemma5.0.4(taking *k* = *n −* 1), we have for min*{ξ,*1*}D ≤ n < D*

(*n*) +
*h*fin(*ψD*) *≤* max *ei*(*n − ξD*) 1*≤i≤m* X*r* (7.3.12) + *bh*max*{n,*(*yh/bh*)*D}* + *o*(*n* + *D*); *h*=1 for *n < ξD* the estimate is just X*r*

(*n*)
*h*fin(*ψD*) *≤ bh*max*{n,*(*yh/bh*)*D}* + *o*(*n*) + *o*(*D*)*.* (7.3.13) *h*=1 Andr´e’s Corollary2.6.1, proved in AppendixBbut also in the self-contained Lemma7.3.17below, permits us to apply the Chudnovsky–Osgood Theorem3.2.13

on functional bad approximability. In the *D →∞* asymptotic, by the continuity of *v 7→ Iu* *v*

(*w*), this entails the total evaluation height upper bounds
X

(*n*)<u>m²</u>
*h∞*(*ψD*) *≤ −* log *|φ* *′*

(0)*|* + *m*(*O*(1) *· O*(1)) *D²* + *o*(*D²*)*.* (7.3.14)
2 *n∈VD* and Z !

|r|m||
|---|---|---|
|h=1|h 0 2 m|r 2 h=1 h|

X

(*n*)
X *h*fin(*ψD*) *≤* max *eiIξm*(*ξ*) + *b* max*{s,yh/bh} ds D²* + *o*(*D²*) 1*≤i≤m* *n∈VD* X !! <u>1</u>2 2 = max *eiIξm*(*ξ*) + *σ m* + *y /bhD* + *o*(*D*)*.* 1*≤i≤m* 2 (7.3.15) Let us give more details on how to obtain (7.3.15) using Theorem3.2.13; the verbatim reasoning applies also to (7.3.14) and to other similar evaluation height estimates in the rest of the section. Firstly, Lemma7.3.17and our standing assump- tions in Theorem7.0.1imply that *f₁,...,fm*are holonomic functions. Let *ε* and *C*(*ε*) be as in the statement of Theorem3.2.13. Throughout this section, the eval-

(*n*) (*n*)
uation heights *h∞*(*ψD*) and *h*fin(*ψD*) get asymptotically upper-estimated with *o*(*D* + *n*) implicit error terms, and with certain explicit nonnegative main terms that are, in all cases, certainly *≥−C* *′* *D*, uniformly in *D ≫* 1 and *ε*; in these esti- mates, *C* *′* as well as the decay rates in the *o*(*D* + *n*) of the error terms only depend

(*n*)
on *m, {fi}*, and *φ*. (For the *h*fin(*ψD*) situation under current highlight, we may of course simply take *C* *′* = 0; we keep *C* *′* to illustrate how the argument in the other situations.) For any *ε >* 0, Theorem3.2.13gives *VD ⊂* [0*,* (*m*+*ε*)(*D*+1)+*C*(*ε*)] with P(*n*) #*VD* = *m*(*D* + 1). Thus the total evaluation height*n∈VDh*fin(*ψD*) is majorized by the 0 *≤ n ≤* (*m*+*ε*)(*D*+1)+*C*(*ε*) sum of (7.3.11), resp. (7.3.12), (7.3.13), minus the overcount of at most *ε*(*D*+1)+*C*(*ε*) terms, to all of which we apply the *≥−C* *′* *D* lower bound to compensate. In the situation at hand, we get asymptotically

X

(*n*)
*h*fin(*ψD*) *n∈VD* X*r* Z*m*+*ε*+*C*(*ε*)*/D* ! *m*+*ε*+*C*(*ε*)*/D* 2 *≤* max *eiI* *ξ*

(*ξ*) + *bh*max*{s,yh/bh} ds D*
1*≤i≤m* 0 *h*=1 + *C* *′* *D*(*ε*(*D* + 1) + *C*(*ε*)) + *o*(*D²*)*.*

By the continuity of *Iu* *v*

(*w*) in *v*, we derive with an arbitrary *ε >* 0 the upper
estimate P(*n*) *r*Z *m*+*ε* ! <u>n∈VDhfin(ψD)</u>+*ε* X *′* lim 2 *≤* max *eiI* *ξm*

(*ξ*) + *bh*max*{s,yh/bh} ds* +*C ε.*
*D→∞ D* 1*≤i≤m* 0 *h*=1 As the left-hand side is independent of the choice of *ε* in Theorem3.2.13, we can let *ε →* 0 and obtain P(*n*) *r*Z *m* <u>n∈VDhfin(ψD)</u> X lim 2 *≤* max *eiIξm*(*ξ*) + *bh*max*{s,yh/bh} ds.* *D→∞ D* 1*≤i≤m* 0 *h*=1 This is exactly (7.3.15).

Now Bost’s slopes inequality (7.2.14) reads, in our situation: X

(*n*) X
(*n*)
deg d *ED ≤ h* *∞*(*ψD*) + *h*fin(*ψD*)*.* (7.3.16) *n∈VD n∈VD* Combining the upper bounds (7.3.7), (7.3.14), and (7.3.15), and picking out the coefficients of the leading *D²* of the *D →∞* asymptotic, we derive by Bost’s inequality (7.2.14) the upper bound

|||m|
|---|---|---|
|φ|φ|i=1 i|
|r 2|r||
|h=1 h|h=1|h h|

X !!

(log *|φ* *′*

(0)*|− σm*)*m² ≤ m O*(1) *· O*(1) + 2 *ξ e* + max *eiIξm*(*ξ*)
1*≤i≤m*

X X !

## + y /bh− 2 u y.

P*r* 2 P*r* The quadratic form*h*=1*yh/bh−* 2*h*=1*uhyh*reaches its minimum when *yh*= *uhbh*for all 1 *≤ h ≤ r*, and thus with (7.3.5) we obtained the desired bound. □

Lemma 7.3.17. *If* log *|φ* *′*

(0)*| > σm, then all the fiare holonomic.*
(See also Corollary2.6.1and its proof in AppendixB.) <u>d</u> *eiei* *Proof.* Applying the differential operator *x* *dx* to remove the terms *n* from the denominators of the coefficients of *fi*, we may and do assume — with no loss of generality for the goal of proving the present lemma — that e = 0. The following then is the familiar calculation as in AppendixB, which in effect gives another proof of (B.0.1), now in the framework of Bost’s slopes inequality. For our concrete purposes here, we need for every *i* to construct a Q(*x*)-linear dependency among
the derivatives *fi,fi′,fi′′,...*. Suppose to the contrary that all those derivatives
are Q(*x*)-linearly independent. With an arbitrary *m* *′* *∈* N, we apply a stripped down form of the main argument of the present section, now to the rank-(*m* *′* + 1)*D* evaluation module *′* M *m*

(*j*)
*ED* = *fi*Z[*x*]*<D,* *j*=0

(*j*) *k*
equipped with the Euclidean norm in which *{fix}* is an orthonormal basis of *ED ⊗*ZR. Then deg ( d *ED*) = 0, and for any *n ∈VD*, we have by the Poisson–Jensen formula (see for instance²⁹ [CDT21, § 2.4]), Z

(*n*) *′* +
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *D* log *|φ*(*z*)*| µ*Haar(*z*) + *o*(*n* + *D*) T and by the prime number theorem,

(*n*)
*h*fin(*ψD*) *≤ σmn* + *o*(*n*)*.*

29We take *d* = 1 and *p*(*x*) = *x* in [CDT21]. There is a minor difference with the assumptions in [CDT21]: we supposed there *fi*(*φ*(*z*)) to be holomorphic on *|z|≤* 1, whereas here we only assume that *fi*(*φ*(*z*)) are meromorphic on *|z| <* 1. For all our estimates on archimedean heights in § 7, this difference is insignificant up to the error term of *o*(*n* + *D*). The point is that for any *ε >* 0, we have *fi*(*φ*((1 *− ε*)*z*)) meromorphic on *|z|≤* 1. There are at most finitely many meromorphic poles of all *fi*(*φ*((1 *− ε*)*z*)) in some neighborhood of D, and we may take a polynomial *h*(*z*) *∈* C[*z*] with *h*(0) = 1 and such that *h*(*z*)*fi*(*φ*((1 *− ε*)*z*)) are all holomorphic on a neighborhood of *|z|≤* 1. We observe that replacing all *fi*(*φ*(*z*)) by *h*(*z*)*fi*(*φ*((1 *− ε*)*z*)) yields the same archimedean estimate once we let *ε →* 0 at the end. See the proof of Lemma7.4.1for details.

Fix an *ϵ >* 0 with log *|φ* *′*

(0)*| > σm*+ *ϵ*. Then there is an *N₀ ∈* N such that, for
all *n ≥ N₀*, we have Z

(*n*) *′* +
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *D* log *|φ*(*z*)*| µ*Haar(*z*) + (*ϵ/*2)*n* + *o*(*D*); T

(*n*)
*h*fin(*ψD*) *≤* (*σm*+ *ϵ/*2)*n.*

Hence, for all *n ∈* N, Z

(*n*) *′* +
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *D* log *|φ*(*z*)*| µ*Haar(*z*) + (*ϵ/*2)*n* + *o*(*D*); T

(*n*)
*h*fin(*ψD*) *≤* (*σm*+ *ϵ/*2)*n* + *o*(*D*)*.*

By the slopes inequality (7.2.14) and log *|φ* *′*

(0)*| > σm*+ *ϵ*, it ensues that
X *∞*

(*n*) (*n*+1) (*n*)
X

(*n*)
0 = deg ( d *ED*) *≤* rank(*ED /ED*) *· h*(*ψD*) = *h*(*ψD*) *n*=0 *n∈VD* ! Z X *≤− n* (log *|φ* *′*

(0)*|− σm− ϵ*) + (*m*
*′* + 1)*D²* log + *|φ*(*z*)*|µ*Haar(*z*) + *o*(*D²*) *n∈VD* T  *′*  (*m* +1) X *D−*1 Z *≤−* *n* (log *|φ* *′*

(0)*|− σm− ϵ*) + (*m*
*′* + 1)*D²* log + *|φ*(*z*)*|µ*Haar(*z*) + *o*(*D²*) *n*=0 T *′* Z (*m* + 1)*D′ ′* 2 + 2 = *−* (log *|φ* (0)*|− σm− ϵ*) + (*m* + 1)*D* log *|φ*(*z*)*|µ*Haar(*z*) + *o*(*D*) 2T (7.3.18) Comparing the leading asymptotic order *D²* coefficients and then letting *ϵ →* 0, we have R *′* <u>2</u> <u>T</u> <u>log</u> + <u>|φ(z)|µHaar(z)</u> *m* + 1 *≤* *′* *< ∞,* log *|φ* (0)*|− σm*

contrary to our assumption that *m* *′* could be arbitrarily large. □

Example 7.3.19. For the case (see § 13) t 0 2 2 2 2 2 2 2 2 2 2 2 2 2 b := 0 0 0 2 2 2 2 2 2 2 2 2 2 2

of relevance to the proof of TheoremA, we compute

*♭*<u>2 · 1</u> 2 <u>+ 2 · 3</u> 2 <u>191</u> *τ* (b) = (2 + 2) *−* 2 =*.* 14 49

Example 7.3.20. For the case (see § 14.5) t 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 b := 0 0 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2

of relevance to the proof of TheoremC, we also compute

*♭*<u>2 · 1</u> 2 <u>+ 2 · 3</u> 2 <u>1136</u> *τ* (b) = (2 + 2) *−* =*.*

7.4. The convexity enhancement of the Bost–Charles bound. We follow the same outline as in § 7.3, working with the same evaluation module *ED* and using the same non-archimedean evaluation heights estimate. The improvement is from the optimal use of the dilated maps *φr*(*z*) := *φ*(*rz*) at the step of the archimedean evaluation height estimate.
(*n*)
In order to estimate *ψD*at the vanishing filtration jumps P *n ∈VD*, we consider *−*1 1 *m n* *Qi∈* Z[*x*]*≤D*= Γ(PZ*, O*(*D*)) such that *s* :=*i*=1*fiQi*= *cnx* +*...* has exact vanishing order *n* at *x* = 0. We can view *s* as a formal section of *O*(*D*), and then *s*(*x*) *· x* *D* is canonically a formal function. Recall that we have endowed *ED* with a Euclidean norm induced by the Hermitian line bundle *L* = *O*(1), on which the Hermitian metric is induced by *φ∗*log + *|z|* *−*1. By extension, we define *Lr*to be the line bundle *O*(1) equipped with the Hermitian metric induced from (*φr*)*∗*log + *|z|* *−*1. Explicitly:   X <u>1</u> Y *∥*1(*y*)*∥* *Lr* := exp *−* log + = *|z/r|.* *−*1 *|z|* *z∈φr*(*y*) *z∈D*(0*,r*)*,φ*(*z*)=*y*

As a generalization of (7.3.9), we have the following archimedean evaluation height estimate in which we can take the optimal radius parameter *r* = *r*(*n*):

Lemma 7.4.1. *For any* 0 *< r ≤* 1*, we have*

(*n*) *′r*
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *D*(*L· Lr*) + *o*(*D*)*.*

*Proof.* We assumed the functions *φ* *∗* *f* *i*

(*z*) = *fi*(*φ*(*z*)) to be meromorphic on *|z| <* 1.
Let us firstly remark that we can reduce the proof to the stronger assumption that *φ* *∗* *f* *i∈M*(D), namely that *fi*(*φ*(*z*)) is meromorphic on an open neighborhood of *|z| ≤* 1, for all 1 *≤ i ≤ m*. Indeed, in the following proof, for *r <* 1, we only use the assumption that the *φ* *∗* *f* *i*are meromorphic on an open neighborhood of *|z|≤ r*; therefore we only need to discuss the reduction step for *r* = 1. Of course this particular *r* = 1 case is indeed the estimate by Bost and Charles recalled in (7.3.9). Nevertheless, we spell out a limit argument for deducing the *r* = 1 case from the *r <* 1 case, for the same reduction can be applied in the proofs in §§ 7–8 to allow us to assume *φ* *∗* *f* *i∈M*(D). Note that

lim log *|φ* *′r*

(0)*|* = log *|φ*
*′*

(0)*|,* lim *L· Lr*= *L· L.*
*r→*1 *r→*1 *−* (*n*) Therefore, the *r →* 1 limit of the inequality on *h∞*(*ψD*) gives

(*n*) *′*
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *D*(*L· L*) + *o*(*n* + *D*)*.*

This gives the desired inequality with *r* = 1 since *o*(*n* + *D*) = *o*(*D*) by Theo- rem3.2.13and Lemma7.3.17. And so we start from the meromorphy *φ* *∗* *f* *i∈M*(D) of all pullbacks. Choose and fix a holomorphic function *h ∈O*(D) such that *h*(0) = 1 and all *h · φ* *∗* *f* *i∈O*(D) are holomorphic. We follow the notation P *hr*(*z*) := *h*(*rz*) for *r ∈* (0*,*1] and *z ∈* D. Then, *m n −n ∗ D* for any *s* =*i*=1*fiQi*= *cnx* +*...* as above, *z hr*(*z*) *· φrs*(*x*) *· x ∈ O*(D) is a holomorphic function whose *z* = 0 value equals *cnφ* *′r*

(0) *n* *̸*= 0. Therefore
log *z* *−n* *hr*(*z*) *· φ* *∗* *rs*(*x*) *· x* *D* is a subharmonic function on D. We modify the computation in [Bos20, §10.5.5]. Instead of using *φ* as in *loc.* *cit.*, we apply the Poisson–Jensen formula — or the subharmonic property — to

this subharmonic function log *|z* *−n* *hrφ* *∗* *r* (*s*(*x*) *· x* *D* )*|*. This gets us the upper bound Z log *|cn|≤−n*log *|φ* *′r*

(0)*|* + log *|hrφ*
*∗* *r* (*s*(*x*) *· x* *D* )*| µ*Haar ZT (7.4.2) = *−n*log *|φ* *′r*

(0)*|* + log *|φ*
*∗* *r* (*s*(*x*) *· x* *D* )*| µ*Haar+ *O*(1)*.* T Now we claim the identity Z *D*(*L· Lr*) = *−* log *∥φ* *∗* *r* *x* *−D* *∥* *φ∗L* *⊗D µ*Haar*.* (7.4.3) T *r*

To prove it, we start from the Poincar´e–Lelong formula that gives: <u>i</u>*∗ −D ∗ ⊗D* *∂∂* log *∥φr*(*x*)*∥* *φ∗L* *⊗D* = *−c₁ φ Lr,* *π r* <u>i</u>+ *−*1 *∂∂* log *|z|* = *−δ₀* + *µ*Haar*.* *π* Therefore, by the Green–Stokes formula, we find Z *−* log *∥φ* *∗* *r* *x* *−D* *∥* *φ∗L* *⊗D µ*Haar ZT *r*

*∗ −Di*+ *−*1 *∗ −D* = *−*log *∥φrx ∥* *φ∗L* *⊗D ∂∂* log *|z| −* log *∥φrx ∥* *φ∗L* *⊗D |z*=0 ZD *r π r* <u>i</u>*∗ −D* + *−*1 d*∗* *⊗D* = *− ∂∂* log *∥φrx ∥* *φ∗L* *⊗D* log *|z|* + deg *φrL |z*=0 ZD *π r*

+ *−*1 *∗ ⊗D*d*⊗D* = log *|z| c₁*(*φrL*) + deg *L |x*=0 D = *D ·* (*ι,φr*) *∗* *L·* ([0]*,*log + *|z|* *−*1 )

= *D · L·* (*ι,φr*)*∗*([0]*,*log + *|z|* *−*1 )

## = D · L· Lr.

proving (7.4.3). At this point, by (7.4.2) and the pointwise decomposition

log *|φ* *∗* *r* (*s*(*x*) *· x* *D* )*|* = log *∥φ* *∗* *r* *s∥* *φ∗L* *⊗D −* log *∥φ* *∗* *r* *x* *−D* *∥* *φ∗L* *⊗D* (7.4.4) *r r* inside the T integrands, the lemma follows if we prove an *o*(*D*) bound on the T integral of the first term on the right-hand side of (7.4.4) under the assumption *∥s∥≤* 1. If in place of the integration measure *µ*Haarwe had a continuous measure *µ* on D, we would have had a constant *C* such that *Cφ* *∗* *ν ≥ µ*, and then we would have had Z <u>12</u> 0 *≥* log *∥s∥≥* max log *∥Qi∥* = max log *∥Qi∥* *L* *ν* 1*≤i≤m* 21*≤i≤m X*(C) Z Z *′*1*∗* 2 *′ ∗* *≥ C* + log *∥φ s∥* *φ∗L* *µ ≥ C* + log *∥φ s∥* *φ∗L* *µ,* 2D T

where *C* *′* is a constant depending only on *m,fi,C*, and is independent of *D*. We obtain the desired bound with *µ*Haarin place of *µ* upon approximating log + *|z* <u>1</u> *|* (the Green function of *µ*Haar) by smooth Green functions. See § 8.2.11for details. □

Next, we explicitly calculate the arithmetic intersection number *L· Lr*:

Lemma 7.4.5. *For* 0 *< r ≤* 1*, we have* Z *L· Lr*= log *|φ*(*z*) *− φ*(*rw*)*| µ*Haar(*z*)*µ*Haar(*w*)*.* T²

*Proof.* Recall from the discussion above that we have, straight from the definition, Z *L· Lr*= log + *|z|* *−*1 *c₁*(*φ* *∗* *r*

*L*) + deg ( d *L|x*=0)*.*
D

From the definition of *L* and the functorial behavior of the Chern form under pushforward [BC22, Proposition 3.4.5(2)], we have Z *c₁*(*φ* *∗* *r*

*L*) = *φ* *∗* *r* *φ∗µ*Haar*, L· Lr*= log
+ *|z|* *−*1 *φ* *∗* *r* *φ∗µ*Haar+ deg ( d *L|x*=0)*.* D Q Recall again from the discussion above, and from *∥*1(*x*)*∥* *L* = *z∈*D*,φ*(*z*)=*x* *|z|* and using the Poisson–Jensen formula, that   Y deg ( d *L|* *x*=0) = *−*log *∥x* *−*1 *∥* *L x*=0 = *−*log (*φ*(*z*)) *−*1 *|z|* *x*=0 *z∈*D*,φ*(*z*)=*x* X = log *|φ* *′*

(0)*|* + log *|z|*
*−*1

0*̸*=*z∈*D*,φ*(*z*)=0 Z = log *|φ*(*z*)*|µ*Haar(*z*)*,* T where both the product and sum count with multiplicities. We follow the same computation as in [BC22, §5.4 and Example 5.3.2.1]. Note that on C² (with coordinates *x,y*), we have

<u>i</u>*−*1 *∂∂* log *|x − y|* = *−δ*∆(C)*,* *π*

where ∆(C) denotes the diagonal divisor on C². For every *z ∈* T *⊂* D, we have (here we also view *φ*(*z*) as the constant function that maps all points on D to *φ*(*z*))

*φ* *∗* *r* *φ∗δz*= *φ* *∗* *r* *δ* *φ*(*z*)= (*φr,φ*(*z*)) *∗* *δ* ∆(C)

*∗i* <u>i</u> = (*φr,φ*(*z*)) *∂∂* log *|x − y|* = *∂∂* log *|φr*(*w*) *− φ*(*z*)*|.* *π π*

Therefore for a fixed *z*, by using the Green–Stokes formula (it is alright here even though the Green functions are not smooth like in [BC22]), we have Z Z + *−*1 *∗* + *−*1<u>i</u> log *|w| φrφ∗δz*= log *|w| ∂∂* log *|φr*(*w*) *− φ*(*z*)*|* D ZD *π* <u>i</u>+ *−*1 = *∂∂* log *|w| ·* log *|φr*(*w*) *− φ*(*z*)*|* ZD *π*

= (*µ*Haar(*w*) *− δw*=0) *·* log *|φr*(*w*) *− φ*(*z*)*|* ZD = log *|φr*(*w*) *− φ*(*z*)*|µ*Haar(*w*) *−* log *|φ*(*z*)*|.* T

We now integrate over *z* on T and then we have Z Z log + *|w|* *−*1 *φ* *∗* *r* *φ∗µ*Haar= log *|φr*(*w*) *− φ*(*z*)*|µ*Haar(*z*)*µ*Haar(*w*) D T Z 2

*−* log *|φ*(*z*)*|µ*Haar(*z*)*.* T We arrive at the claimed formula Z Z *L· Lr*= log + *|z|* *−*1 *φ* *∗* *r* *φ∗µ*Haar+ log *|φ*(*z*)*|µ*Haar(*z*) ZD T

= log *|φr*(*w*) *− φ*(*z*)*|µ*Haar(*z*)*µ*Haar(*w*)*.* T² □

*Proof of Theorems7.1.6and7.1.10.* By Lemma7.1.4, we have that *T*b(*r,φ*) as a function in log*r* is nondecreasing and convex. Therefore it suffices to prove Theo- rem7.1.6. By Lemmas7.4.1and7.4.5, using the slopes notation (7.1.7), we have

(*n*)
that for *n/D ∈* [*αk,αk*+1], the optimal bound for *h∞*(*ψD*) is obtained by using *r* *k*among 0 *≤ k ≤ l*; here we set *α₀* = 0*,αl*+1= *m*. Note, once again, that by Corollary2.6.1and Theorem3.2.13we have (for any *ε >* 0 and *D ≫ε*1) the con- tainment *VD ⊂* [0*,* (*m* + *ε*)(*D* + 1) + *C*(*ε*)]. For *n ∈* [*mD,*(*m* + *ε*)(*D* + 1) + *C*(*ε*)],

(*n*)
we use the bound for *h∞*(*ψD*) obtain with the full radius *rl*= 1. Letting *ε →* 0, by a similar argument to the proof of Theorem7.0.1(see the proof of (7.3.15)), we deduce from Lemmas7.4.1and7.4.5and a straightforward computation that X

(*n*)
*h*fin(*ψD*) *n∈VD* 2 X*l* ! <u>m</u>*′* b( <u>1</u>2+1 2 2 2 *≤ −* log *|φ* (0)*|* + (*αk*+1*− αk*)*T rk,φ*) *−* (*αk− αk*) log*rkD* + *o*(*D*) 2 2 *k*=0 2 X*l* ! <u>m</u>*′* b(1 <u>1</u>2 2 2 = *−* log *|φ* (0)*|* + *mT,φ*) *− αk*(log*rk−* log*rk−*1) *D* + *o*(*D*)*.* 2 2 *k*=1

Then the desired bound follows this estimate combined with (7.3.15) and (7.3.7). □

Example 7.4.6. In the proof of TheoremA, we use *φ* as in § A.5, where we have *L· L* = 11*.*844*...* and *m* = 14. We first apply Theorem7.1.6with *l* = 1 and *r₀* = *e* *−*1*/*2 *,r₁* = 1. We compute

*Le−*1*/*2 *· L* = 10*.*5739*...,*

and the slope <u>L· L − Le</u>*−*1*/*2 <u>· L</u>
*α₁* = = 2*.*5410*....*
log *r₁ −* log *r₀* Therefore, the convexity saving is <u>1</u> <u>α²(logr − logr)</u> <u>m 1 1 0</u>
= 0*.*27243*....*
log *|φ′*(0)*|− τ*(b; e)

In other words, we obtain the proof by contradiction with

<u>L· L −</u> <u>m</u> <u>1</u> <u>α₁</u> 2 <u>(log r₁ − log r₀)</u> *′*
= 13*.*99303*... −* 0*.*27243*...* = 13*.*7206*... <* 14*.*
log *|φ* (0)*|− τ*(b; e) (7.4.7) We refine this further by taking more radii:

*r₀* = *e* *−*1 *, r₁* = *e* *−*1*/*2 *, r₂* = *e* *−*1*/*4 *, r₃* = 1*.*

At these radii, we compute the corresponding Bost–Charles characteristic integrals:

*T* b(*r₃,φ*) = *L, L* = 11*.*844*...,*

*T* b(*r₂,φ*) = *L* *e* *−*1*/*4 *· L* = 11*.*049*...,*

*T* b(*r₁,φ*) = *L* *e* *−*1*/*2 *· L* = 10*.*573*...,*

*T* b(*r₀,φ*) = *L* *e* *−*1 *· L* = 9*.*8766*...*;

## and the corresponding slopes:

*α₁* = 1*.*3943*...,α₂* = 1*.*9018*...,α₃* = 3*.*1802*....*

We thus derive the following convexity saving in the holonomy bound: <u>1</u> P₃ <u>α²(logr − logr)</u> <u>m k=1 k k k−1</u> = 0*.*37171*...*; log *|φ′*(0)*|− τ*(b; e)

In other words, the refined holonomy bound is

13*.*99303*... −* 0*.*37171*...* = 13*.*621*...* (7.4.8)
Example 7.4.9. In order to prove TheoremA, as discussed in RemarkA.5.2, we could try to only use the 9 functions (without integrations). Then Theorem7.1.6 with *l* = 3 in the above example gives <u>1</u> P₃ 2

<u>11.844... −</u>
<u>9 k=1</u> <u>αk(logrk− logrk−1)</u> <u>5448339453535586608000000000</u> = 9*.*4203*... <* 10*,* log 256 *·* 8658833407565631122430056127 *−* 2 *·* 157*/*81

which comes nearer to the 9 threshold but it remains insufficient to draw a contra- diction with 9 functions. This is why we need the integrations idea.

7.5. Binomial metrics: proof of Theorem7.1.13. We recall our assumption on the denominator types of *{fi}*. Set *u₀* := 0 and *ur*+1:= *m*. For 0 *≤ h ≤ r*, if *uh< i ≤ uh*+1, then

||∞||
|---|---|---|
|i,0|n=1 i,n|h|
|r|u||
|h=0 i=u|+1|r r|

X <u>x</u>*n* *f* *i*

(*x*) = *a* + *a*
*e* *i* *, ai,n∈* Z*.*
*n* [1*,...,b₁ · n*]*···* [1*,...,b · n*]

We take our evaluation module to be the following free Z-module of rank *mD*:

M M*h*+1[1*,...,ξD*]*ei* *ED* = *fi*Z[*x*]*<D.*
[1*,...,uh*+1*bh*+1*D*]*···* [1*,...,u b D*]
*h*

We endow *ED* with the Euclidean norm that has *{fix* *k* *}* 1*≤i≤m,*0*≤k<D*as an orthog- *k D*(*λt* *r* +*µt*) onal basis with vector lengths *∥x ∥* = *e*, where *t* = *k/D*. Recall from our assumption that *λ >* 0 and *r >* 1. We use *ED* to denote this Euclidean lattice.

Applying the defining formula (7.2.3) of deg d *ED* to the Q-basis *{fix* *k* *}* 1*≤i≤m,*0*≤k<D* of *ED ⊗* Q, we compute, as *D →∞*:   Z

|1 r|r−1||r|
|---|---|---|---|
|0 m i=1 i|h=0 r 2 h=1 h h|h+1 m i=1|h j=h+1 2 i|

X X deg d *ED* = *−m λt* + *µtdt D²* +  (*u − u*) *u* *j* *b* *j* *D²*

X !

*− ξ e D²* + *o*(*D²*) (7.5.1)

X X ! <u>λ µ</u>2 2 = *−m* + *D* + *u b − ξ e D* + *o*(*D*)*.* *r* + 1 2

Again we let *F*Q:= QJ*x*K, and we filter it by the *x* = 0 vanishing order:

(0) (1) (*n*)
*F*Q= *F*Q*⊇ F*Q*⊇···⊇ F*Q*⊇··· ,*

where

(*n*) *k*
*F*Q:= SpanQ*{x* : *k ≥ n}.*

(*n*) (*n*+1)
The graded piece *F*Q*/F*Qis a one dimensional Q-vector space generated by the image of *x* *n* under the quotient map. The Euclidean lattice structure on

(*n*) (*n*+1) *n*
*F*Q*/F*Qis given by the free rank one Z-module generated by the image of *x* and the Euclidean norm with *∥x* *n* *∥* = 1. This is the same as in § 7.3up to a shift by *−D* in the power of *x*. As in § 7.3, we the have natural injective *evaluation map ψD*: *ED → F*Q, in-

(*n*) (*n*) (*n*+1) (*n*) (*n*+1)
ducing injections on the graded pieces *ψD*: *ED /ED → F*Q*/F*Q. We still

(*n*) (*n*+1)
have rank *ED /ED ∈{*0*,*1*}*, and the cardinality # n *VD* = rank *ED* o= *mD* of the

(*n*) (*n*+1)
vanishing filtration jumps set *VD* = *n ∈* N : rank *ED /ED* = 1.

(*n*) (*n*)
We now provide upper bounds on the evaluation heights *h∞*(*ψD*) and *h*fin(*ψD*). For *v ∈ M*Q, by the definition of the local evaluation height *hv*, we consider

(*n*) (*n*+1)
an arbitrary (*Qi*)1*≤i≤m∈ ED* ∖ *ED*, and our task is to provide an upper bound on log P *|cn|v−*log*∥*(*Qi*)1*≤i≤m∥ED,v*, where *cn*denotes the coefficient of *x* *n* in *m* *i*=1*fi*(*x*)*Qi*(*x*), and *|·|v*is the usual *v*-adic norm on Q.

(*n*)
For *v* = *∞*, we use the equivalent interpretation of *h∞*(*ψD*) by considering any

(*n*) (*n*+1)
(*Qi*)1*≤i≤m∈ ED,*R∖ *ED,*Rwith *∥*(*Qi*)1*≤i≤m∥ED,∞≤* 1, and providing an upper

(*n*)
bound on log *|cn|∞*, which is then our upper bound for *h∞*(*ψD*). By definition of our binomial metric, upon writing momentarily *t* := *k/D*, the unit ball condition *−D*(*λt* *r* +*µt*) *∥*(*Qi*)1*≤i≤m∥ED,∞≤* 1 implies the bounds *|αi,k|∞≤ e* on the coefficients P*D−*1 *k* of *Qi*(*x*) =*k*=0*αi,kx*, for all 1 *≤ i ≤ m*. P*∞* *′i,n n* For simplicity of notation, we write *fi*(*x*) =*n*=0*a x*. By assumption, all *f* *i*converge on the closed disc *D*(0*,ρ*) for all *ρ < R*. We use this information to

(*n*)
derive an upper bound on *h∞*(*ψD*) which is useful on a certain range of *n/D*. The analyticity on D*ρ*means that *|a* *′i,k* *|* *∞*= *Oρ*(*ρ* *−k* ), where the implicit constant only depends on *ρ,f₁,...,fm*, but not on *k*. Hence, for arbitrary *n ∈* N, we derive from

X *m* min(X*n,D−*1) *c* *n*= *αi,ka* *′i,n−k* *,* thus *|cn|∞≤ mD* max *|αi,k|∞·|a* *′i,n−k* *|* *∞.* 1*≤i≤m,* *i*=1 *k*=0 0*≤k≤*min (*n,D−*1)

## the following archimedean evaluation heights bound:

(*n*) *r*
*h∞*(*ψD*) *≤* max *{−λt − µt −* (*n/D − t*) log *ρ} D* + *oρ*(*D*)*.* (7.5.2) 0*≤t≤*min*{*1*,n/D}*

The function of *t ∈* [0*,*min*{*1*,n/D}*] under the maximum is concave, and in particular unimodal. From here it is easy to justify the *ρ → R* *−* limit:

(*n*) *r*
*h∞*(*ψD*) *≤* max *{−λt − µt −* (*n/D − t*) log *R} D* + *o*(*n* + *D*)*.* 0*≤t≤*min*{*1*,n/D}* (7.5.3) We include the details of this limiting argument as it also reveals the limit point *ρ* = *R* *−* to indeed be the optimal choice to make in (7.5.2) across *ρ ∈* (0*,R*). Let us denote the maximizers of the unimodal functions under the curly brackets in (7.5.3) and (7.5.2) to be at *t* := *tR*and *t* := *tρ*, respectively. We have, noting that by definition 0 *≤ tR,tρ≤* min*{*1*,n/D}*:

max *{−λt* *r* *− µt −* (*n/D − t*) log *ρ}≥−λt* *r* *R− µtR−* (*n/D − tR*) log*ρ* 0*≤t≤*min*{*1*,n/D}* = (log *R −* log*ρ*)(*n/D − tR*) + max *{−λt* *r* *− µt −* (*n/D − t*) log *R}* 0*≤t≤*min*{*1*,n/D}* *≥* max *{−λt* *r* *− µt −* (*n/D − t*) log*R*)*},* 0*≤t≤*min*{*1*,n/D}*

and similarly,

max *{−λt* *r* *− µt −* (*n/D − t*) log *R}≥−λt* *r* *ρ− µtρ−* (*n/D − tρ*) log*R* 0*≤t≤*min*{*1*,n/D}* = *−*(log *R −* log*ρ*)(*n/D − tρ*) + max *{−λt* *r* *− µt −* (*n/D − t*) log *ρ}* 0*≤t≤*min*{*1*,n/D}* *≥−*(log *R −* log*ρ*)(*n/D*) + max *{−λt* *r* *− µt −* (*n/D − t*) log *ρ}.* 0*≤t≤*min*{*1*,n/D}*

This proves (7.5.3), and also the optimality of taking the limit *ρ → R* *−* in (7.5.2). Continuing with the proof, we set *s* := *n/D*, and recall our notation () 1*/*(*r−*1) <u>max{0,log R − µ}</u> *χ₀* := min 1*,* *λr*

from the statement of the theorem under proof. Its meaning is the following. By the same computation as in the proof of Lemma7.1.15, the following archimedean evaluation height bound is valid in the range *s ≥ χ₀*:

(*n*)
*h∞*(*ψD*) *≤* Γ(log *R,r,λ,µ*) *− s*log *R D* + *o*(*n* + *D*); (7.5.4)

whereas in the range 0 *≤ s ≤ χ₀*, the following improvement holds:

(*n*) *r*
*h∞*(*ψD*) *≤* (*−λs − µs*)*D* + *o*(*n*) + *o*(*D*)*.* (7.5.5)

Saying that *s ∈* [0*,χ₀*] is the domain of improvement of (7.5.5) over (7.5.4) is exactly the definition of *χ₀*. For the range *s > χ₀*, we instead use the Poisson–Jensen formula applied to the logarithm of the holomorphic function

X *m* !

*h*(*z*) *· φ* *∗* *f* *i* *Qi· z* *−n* *∈O*(D)*,* *i*=1

where an arbitrary *h ∈O*(D) is fixed subject to *h*(0) = 1 and *h · φ* *∗* *f* *i∈O*(D) for all *i* = 1*,...,m*. We derive the usual bound (here we also use *|·|∞*to denote the usual absolute value on C):

log *|cn|∞* Z X *m* !

*≤−n*log *|φ* *′*

(0)*|* + *h · φ*
*∗* *f* *i* *Qiµ*Haar T *i*=1 *∞* Z *≤−n*log *|φ* *′*

(0)*|* + max (log *|αi,k|∞*+ *k*log *|φ*(*z*)*|∞*) *µ*Haar+ *o*(*D*) ZT 1*≤i≤m,*0*≤k≤*min*{n,D−*1*}*
*≤−n*log *|φ* *′*

(0)*|* + max (*D*(*−λ*(*k/D*)
*r* *− µ*(*k/D*)) + *k*log *|φ*(*z*)*|∞*) *µ*Haar+ *o*(*D*)*.* T 0*≤k≤*min*{n,D−*1*}*

Therefore, by the definition of *T* (*φ*;*r,λ,µ*) via the Legendre transform Γ(*x*;*r,λ,µ*) of the binomial metric weight function *λt* *r* + *µt*, we derive the following for our upper bound on all the archimedean evaluation heights:

(*n*) *′*
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|* + *DT*(*φ*;*r,λ,µ*) + *o*(*D*)*.* (7.5.6)

Note that bound (7.5.4) is better than (7.5.6) if and only if

<u>n T (φ;r,λ,µ) − Γ(logR;r,λ,µ)</u> *≤ χ₁* := *′* *.* *D* log *|φ* (0)*|−* log*R*

Hence, by Theorem3.2.13(letting *ε →* 0 right after taking *D →∞*), we have

() X

(*n*)
lim sup *D* *−*2 *h∞*(*ψD*) *D→∞* *n∈VD* Z*χ* 0 Z*χ* 1 *≤* (*−λs* *r* *− µs*)*ds* + Γ(log*R*;*r,λ,µ*) *− s*log*R ds* 0 *χ₀* Z*m* + *T* (*φ*;*r,λ,µ*) *− s*log *|φ* *′*

(0)*| ds*
(7.5.7) *χ₁* <u>m²</u>*′*<u>(T (φ;r,λ,µ) − Γ(logR;r,λ,µ))</u> 2 = *mT*(*φ*;*r,λ,µ*) *−* log *|φ* (0)*|−* *′* 2 2(log *|φ* (0)*|−* log*R*)

2<u>1 1</u> *− χ₀*Γ(log*R*;*r,λ,µ*) + *χ₀*(log *R − µ*) *−.* 2 *r*(*r* + 1)

(*n*)
Next we turn to estimating *h*fin(*ψD*). Considering an arbitrary (*Qi*)1*≤i≤m∈*

(*n*) (*n*+1)
*ED* ∖*ED*, our task is for each prime *p* to provide an upper bound on log *|cn|p*. Since the Z-lattice *ED* here has essentially the same structure as the one in § 7.3, the argument there yields for the total finite evaluation height the upper bound:

() *r* ! X

(*n*)<u>1</u>
X lim sup *D* *−*2 *h*fin(*ψD*) *≤ σmm²* + *u²hbh*+ max *eiIξm*(*ξ*)*.* *D→∞* *n∈VD* 2 *h*=1 1*≤i≤m*

(7.5.8)

We plug (7.5.1), (7.5.7), and (7.5.8) into (7.2.14) and derive:

2 X*r*X*m* !! *m′*122*m* log *|φ* (0)*|− σm*+ 2 *uhbh−* 2 (*ξ ei*+ max *eiIξ*(*ξ*)) 2 *m m* *i*=1 1*≤i≤m* *h*=1 *λ µ* (*T* (*φ*;*r,λ,µ*) *−* Γ(log*R*;*r,λ,µ*)) 2 *≤m T* (*φ*;*r,λ,µ*) + + *−* *′* *r* + 1 2 2(log *|φ* (0)*|−* log*R*)

2<u>1 1</u> *− χ₀*Γ(log*R*;*r,λ,µ*) + *χ₀*(log *R − µ*) *−,* 2 *r*(*r* + 1)

which rearranges into the claimed bound on *m*. □

Example 7.5.9. In the proof of TheoremA, we use *φ* as in § A.5, and recall that

*m* = 14*,*

*′*<u>5448339453535586608000000000</u> log *|φ* (0)*|* = log 256 *·,* 8658833407565631122430056127 <u>27 191</u> *τ*(b; e) = +*,* 80 49

and that all *fi*have convergence radii at least *R* := 4. Select the following for the binomial metric weight parameters:

*r* = 4*.*7*,λ* = 10*,µ* = *−*4*.*5*.*

## A numerical computation gives

*T* (*φ*; 4*.*7*,*10*, −*4*.*5) = 6*.*5316*...,*

Γ(log 4; 4*.*7*,*10*, −*4*.*5) = 2*.*6429*...,*

with

*χ₁* = 1*.*0522*..., χ₀* = 0*.*57035*...,*

meeting the special assumptions that we made in Theorem7.1.13, and supplying the holonomy bound *m ≤* 13*.*8527*... <* 14. The contradiction supplies a proof of TheoremA(see § 13), with a better numeric than when we use Theorem7.0.1 alone like in § A.5, prior to the convexity enhancement by Theorem7.1.10. If we only work with 9 functions as in RemarkA.5.2, with the same parameters above replacing *m* = 9*,τ*(b *′*; 0) = 2 *·* <u>157</u> 81, we have the bound in Theorem7.1.13 is 9*.*5234*... <* 10, but not enough to draw a contradiction to deduce TheoremA. *△*

7.6. A further improvement. The setup is similar to Theorem7.1.6: fix a set of subradii 1 = *rl> rl−*1*> ··· > r₀ >* 0. The following is the counterpart — and ultimate sharpening — of the archimedean term in the refined bound from § 6. In place of using the Hermitian line bundle *L* = (*ι,φ*)*∗*([0]*,*log
+ *|z|* *−*1 ), we introduce P*l* weights *s₀,...,sl∈* [0*,*1] with total mass*h*=0*sh*= 1, and use the s-weighted average of the Hermitian line bundles defined by the restricted maps *φ*(*rkz*):

Y*l* *′ ⊗sh* *L* := *Lr* *h* *.* *h*=0

Here, by a mild abuse of R-line bundle notation, this is the line bundle *L* = *O*(1) over *X* with Hermitian metric defined by

Y*l* <u>s</u> *∥·∥* *L* *′* := *∥·∥* *L* *h* *.* *r* *h* *h*=0

As in § 7.4, for 1 *≤ k ≤ l*, set

*′ ′*P*l* <u>L · Lrk− L · Lrk−1 h=0sh(Lrh· Lrk− Lrh· Lrk−1)</u> *βk*:= =*.* (7.6.1) log*rk−* log*rk−*1log*rk−* log*rk−*1

We note that by the same argument³⁰ as in Lemma7.4.5we have Z *Lrh· Lrk*= log *|φ*(*rhz*) *− φ*(*rkw*)*| µ*Haar(*z*)*µ*Haar(*w*)*.* T²

Therefore, since all *sh≥* 0, Lemma7.1.4on convexity shows that

0 *≤ β₁ ≤ β₂ ≤···≤ βl.*

As in Theorem7.1.6, we assume *βl≤ m*. (If this condition fails, it usually serves as a stronger bound on *m* anyhow.) We extend the notation by setting *β₀* := 0 and *βl*+1:= *m*. For *n/D ∈* [*βk,βk*+1), we estimate the archimedean evaluation height *′* in terms of *φrk*. Namely, the proof of Lemma7.4.1with *L* replaced by *L* gives

(*n*) *′ ′*
*h∞*(*ψD*) *≤−n*log *|φ* (0)*|− n*log*rk*+ *D*(*L · Lrk*) + *o*(*D*)*.*

Similarly to the proof of Theorem7.1.6, using Theorem3.2.13, we have that *VD ⊂* [0*,* (*m* + *ϵ*)*D*] once *D ≫ϵ*1, and for *n ∈* [*mD,*(*m* + *ϵ*)*D*], we continue to use the

(*n*)
bound on *h∞*(*ψD*) from taking the full radius *rl*= 1. As *D →∞* and then *ϵ →* 0, we obtain () X

(*n*)<u>m²</u>
lim sup *D* *−*2 *h∞*(*ψD*) *≤−* log *|φ* *′*

(0)*|*
*D→∞* *n∈VD* 2

X*l* *′* <u>1</u> + (*βk*+1*− βk*)*L · Lrk−* (*βk* 2+1 *− βk* 2 ) log*rk.* 2 *k*=0

(*n*)
We have the same estimate on *h*fin(*ψD*) as in (7.3.15). Finally,

||r|m|
|---|---|---|
|′ ′|h h=1|i i=1|

<u>m</u> X X !

deg d *ED* = (*L.L*) + *u y* *h− ξ e D²* + *o*(*D²*)*.* 2

30These are actually the same statement upon changing *φ*(*z*) to *φ*(*rkz*) and *r* to *rh/rk*, if *h ≤ k*.

Hence, by the slopes inequality (7.2.14) as before, we get

*m²* (log *|φ* *′*

(0)*|− τ*(b; e)) X*l*
*′ ′* 2+1 2 *′* *≤−mL · L* + *−*(*βk− βk*) log*rk*+ 2(*βk*+1*− βk*)*L · Lrk* *k*=0 X*l* *′ ′ ′* 2 *′ ′* = 2*mL · L₁ − mL · L − −βk*(log*rk−* log*rk−*1) + 2*βk*(*L · Lrk− L · Lrk−*1) *k*=1 X*l* *′ ′* 2 *′ ′ ′* <u>(L · Lrk− L · Lrk−1)</u> = 2*mL · L₁ − mL · L −* log*rk−* log*rk−*1 *k*=1 X*l* *′ ′ ′ ′ ′* = 2*mL · L₁ − mL · L − βk*(*L · Lrk− L · Lrk−*1) *k*=1 X*l* *′ ′ ′ ′* = *mL · L₁ − mL · L* + (*βk*+1*− βk*)*L · Lrk.* *k*=0 (7.6.2) Note that (7.6.2) gives a bound on *m* for every choice of partition s = *{sh}* *lh* =0, and it recovers the convexity saving of Theorem7.1.6as the special case s = (0*,*0*,...,*0; 1). We propose the following choice of *{sh}* *lh* =0. Let us postulate the following system of *l* + 1 inhomogeneous linear equations in the *l* + 1 unknowns *sh*: <u>1</u> *s* *h*= (*βh*+1*− βh*)*,* 0 *≤ h ≤ l, β₀* = 0*, βl*+1= *m.* (7.6.3) *m* This choice is explained in Remark7.6.7below. We suppose the (*l*+1)*×*(*l*+1) coef- ficient matrix of this linear system to have a nonzero determinant, and furthermore that the unique solution *{s* *∗* *h}* has nonnegative components. This solution clearly P*l* *∗ ∗* has*h*=0*sh*= 1, and we can set our *sh*:= *sh*in (7.6.2). The inequality (7.6.2) then reads: X*l* *m²*(log *|φ* *′*

(0)*|− τ*(b; e)) *≤ m s*
*∗* *hLrk· L₁.* *h*=0 In this situation we derive the following refined holonomy bound: P*l* *∗* <u>h=0sh· Lrk· L₁</u> *m ≤* *′* *.* log *|φ* (0)*|− τ*(b; e) We summarize our findings into a theorem:

Theorem 7.6.4. *Assume the same conditions and notation as in Theorem7.0.1.* *Fix a sequence of subradii* 1 = *rl> rl−*1*> ··· > r₀ >* 0*. Assume that the following* *system of l* + 1 *linear inhomogeneous equations in the l* + 1 *unknowns {sh}* *lh* =0 *k* X *−*1P*l* <u>h=0sh(Lrh· Lrk− Lrh· Lrk−1)</u> *m sh*=*, k* = 1*,...,l,* log*rk−* log*rk−*1 *h*=0 (7.6.5) X*l* *s* *h*= 1 *h*=0 *has a unique solution {s* *∗* *h}∈* [0*,*1] *l*+1 *.*

*Then,* P*l* *∗* P*l−*1 *∗* <u>h=0shLrk· L₁ L₁ · L₁ −h=0sh(L₁ · L₁ − Lrh· L₁)</u> *m ≤* *′* = *′*

*.* (7.6.6)
log *|φ* (0)*|− τ*(b; e) log *|φ* (0)*|− τ*(b; e)

Remark 7.6.7. The special assumptions about the linear system (7.6.5) having a unique solution with nonnegative components appears to hold in practice. We do not know if it is a general feature. The heuristic behind this particular choice of *s* *h*= *s* *∗* *h*is to emulate the Euler–Lagrange stationary action principle on our upper bound (7.6.2). Namely, we compute the *d/dsh*derivatives of that upper bound,

X*l* *′ ′* 2 *′ ′ ′* <u>(L · Lrk− L · Lrk−1)</u> 2*mL · L₁ − mL · L −* log*rk−* log*rk−*1 *k*=1 and set these derivatives to 0. *△*

Example 7.6.8. Let us revisit now the first case in Example7.4.6: *l* = 1*,r₀* = *e* *−*1*/*2, and 14 putative functions for TheoremA. We have

*C* := *L₁ · L₁* = 11*.*844*...*

*B* := *L₁ · Le−*1*/*2 = 10*.*573*...*

*A* := *Le−*1*/*2 *· Le−*1*/*2 = 8*.*3717*....*

Now the point of the improvement over the previous bound is that

2*L₁ · Le−*1*/*2 *> L₁ · L₁* + *Le−*1*/*2 *· Le−*1*/*2*.*

We calculate <u>s₀(B−A) + s₁(C−B)</u> *β₁* = = 2(*s₀*(*B−A*) + *s₁*(*C−B*)) *>* 2(*C−B*) = *α₁,* log *r₁ −* log *r₀* whence *∗*<u>1</u>*∗ ∗* *s₀* = *β₁*(*s₀,s₁*) *> α₁/m.* *m* <u>s</u> *∗* <u>0</u> <u>(C−B) α₁(C−B)/m</u> The new convexity saving is by log *|φ′*(0)*|−τ*(b;e) *>* log *|φ′*(0)*|−τ*(b;e), where the latter was the previous convexity saving in Example7.4.6. Explicitly, we find *s* *∗* 0and *s* *∗* 1 as the solution of the two linear equations <u>2 2</u> *s₀* = (*s₀*(*B−A*) + *s₁*(*C−B*))*, s₁* = 1 *−* (*s₀*(*B−A*) + *s₁*(*C−B*))*.* *m m* The solution is *∗*<u>C−B</u> *s₀* = = 0*.*20936*...* *m/*2 + (*A* + *C −* 2*B*) resulting in the following improvement convexity saving over Example7.4.6(com- pare with equation (7.4.7)): <u>s</u> *∗* <u>0</u> <u>(C−B)</u> *′*
= 0*.*31426*...*(*>* 0*.*27243*...*)*.*
log *|φ* (0)*|− τ*(b; e) In other words, the refined holonomy bound on *m* is here

13*.*99303*... −* 0*.*31426*...* = 13*.*678*...,* (7.6.9)
giving a still more comfortable numerical margin for the ultimate contradiction to *m* = 14. (A similar but more complicated computation with four radii instead of two would also yield a slight improvement on equation (7.4.8) in Example7.4.6.) *△*

*At this point, a reader primarily interested in the proof of TheoremsAandC* *can skip directly ahead to § 9on a first reading.*

7.7. On bypassing the Kolchin–Shidlovsky type theorems from § 3.2. At least for our specific and qualitative applications in the present paper, it is tech- nically possible to avoid all recourse to the — fairly technical — zero estimates we collected in § 3.2. As the general case of our abstract holonomy bounds seems somewhat awkward to approach in its full generality³¹ without using the func- tional bad approximability theorems, while on the other hand the Shidlovsky (or Chudnovsky–Osgood) type of input is a golden standard in the subject which — furthermore and more importantly — turns out indispensable for all quantitative refinements in our method to deriving actual Diophantine inequalities on the bad approximability of a period vector by an integer vector, we limit ourselves here to only a few brief indications on how one could technically avoid the appeal to § 3.2 or the purpose of proving certain relaxed versions of our holonomy bounds, still sufficient for all our present applications in this paper. We recall that for all the proofs in this section, we have made the assumption that 0 = *u₀ ≤ u₁ ≤ ··· ≤ ur< ur*+1= *m* in the denominators form (6.0.3), as permutation on the columns of b does not change the assumption on *fi*.
7.7.1. *Discussion for Theorem7.0.1.* We sketch a proof of (7.0.3) that bypasses § 3.2 under assuming the stronger positivity condition log *|φ*
*′*

(0)*| > σm*+max(*ei*) in place
of (7.0.2). In our application to TheoremA, and to at least some weaker form (i.e., with 10 *−*6 replaced by a smaller explicit positive number) of TheoremC, this con- dition is satisfied since log *|φ* *′*

(0)*|* = log 256 *·*
8658833407565631122430056127 <u>5448339453535586608000000000</u> *>* 5*.*08 *>* 4 + 1 = *σm*+ max *m* *i*=1(*ei*) in § A.5.

(*n*) (*n*)
Let *h∞*(*ψD*)*, h*fin(*ψD*) denote the main terms in the bounds on the archimedean,

(*n*) (*n*)
resp. finite evaluation heights *h∞*(*ψD*)*,h*fin(*ψD*) that we proved in (7.3.9), resp. (7.3.11), (7.3.12), and (7.3.13); in *h*fin, we take the optimal parameters choices *yh*:= *bhuh* that we used at the end of our proof. Thus the global evaluation height has an

(*n*) (*n*) (*n*)
upper bound with main term *h*(*ψD*) = *h∞*(*ψD*) + *h*fin(*ψD*) given by

X*r* !

*− n*log *|φ* *′*

(0)*|* + *D O*(1) *· O*(1) + *bh*max*{n,uhD}*
*h*=1(7.7.2)

+ *nχ*[0*,ξ*](*n/D*) max *eiJξ*(*n/D*)*,* 1*≤i≤m*

where *ξ ∈* [0*,m*] is our cutoff parameter from the definition of *τ* *♯* in our estimates, and we set for *s ≥* 1   *⌊*(*s−*1)*/* X max(1*,ξ*)*⌋* + 1  + 1 *ξ* *Jξ*(*s*) :=  1*/j* + *−*; *s* *j*=1 *⌊*(*s* + (*ξ −* 1))*/*max(1*,ξ*)*⌋ s*

and for *s <* 1, + <u>ξ</u> *Jξ*(*s*) := 1 *−.* *s*

31We do not have such a proof.

By our proof, we only need to show that

X

(*n*) *mD* X*−*1
(*n*)
*h*(*ψD*) *≤ h*(*ψD*) + *o*(*D²*)*.* *n∈VD n*=0

To this end, it is sufficient to show that for *n ≥ mD*, we have

(*n*) (*n*
*′* ) *h*(*ψD*) *≤* min *′* *h*(*ψD*) + *o*(*D*)*.* (7.7.3) 0*≤n <mD*

We observe *Jξ*(*s*) is a continuous function in *s* which is piecewise smooth on the intervals of the form (*kξ* + 1*,* (*k* + 1)*ξ*)*,*((*k* + 1)*ξ,*(*k* + 1)*ξ* + 1), where *k ∈* N. Moreover X *k* <u>1</u> *Jξ′*(*s*) = *−* 2 1*/j ≤* 0 *s* *j*=1 on *s ∈* (*kξ* + 1*,* (*k* + 1)*ξ*), and   X *k* <u>1</u>  2 *Jξ′*(*s*) = *−* 2 *−ξ* + 1*/j ≤ ξ/s* *s* *j*=1

on *s ∈* ((*k* + 1)*ξ,*(*k* + 1)*ξ* + 1). Moreover, *Jξ*(*s*) = 0 for *s ∈* (0*,*min*{*1*,ξ}*]. Hence *Jξ*(*s*) + *ξ/s* is a decreasing function of *s ∈* R*>*0, and in particular, its [*ξ, ∞*) maximum is taken at *s* = *ξ*, with value 1. We analyze the function

*′ m* *F* (*s*) := *−s* log *|φ* (0)*|− σm−* (max*ei*)*Jξ*(*s*)*.* *i*=1

It is continuous on *s ∈* R*>*0and piecewise smooth on the intervals of the form (*kξ* + 1*,* (*k* + 1)*ξ*)*,*((*k* + 1)*ξ,*(*k* + 1)*ξ* + 1). For *s ≥ ξ*, in each of those intervals,

*F* *′*

(*s*) = *−* log *|φ*
*′*

(0)*|− σm−* max *eiJξ*(*s*) + max (*ei*) *sJ*
*′*

(*s*)
1*≤i≤m* 1*≤i≤m*

*≤−* log *|φ* *′*

(0)*|− σm−* max *eiJξ*(*s*) + max *eiξ/s*
1*≤i≤m* 1*≤i≤m*

*≤−* log *|φ* *′*

(0)*|* + *σm*+ max *ei<* 0*.*
1*≤i≤m*

Note that since *uh< m* and *ξ ≤ m*, we have for *n ≥ mD*:

(*n*) *′*
*h*(*ψD*) = *−n*log *|φ* (0)*|* + *D O*(1) *· O*(1) + *σmn* + *n* max *eiJξ*(*n/D*)*.* 1*≤i≤m*

(*n*)
Our discussion then shows that *h*(*ψD*) is a decreasing function in *n* on the

(*n*)
requisite range *n ≥ mD*. In fact, the same argument applies to see that *h*(*ψD*) is a decreasing function on the whole *n ∈* N. More precisely, for *n/D ≥ ξ* and *n/D ∈* [*uh,uh*+1], we have

X*r* ! X *h* !

(*n*) *′*
*h*(*ψD*) = *− n*log *|φ* (0)*|* + *D O*(1) *· O*(1) + *ukbk*+ *bkn* *k*=*h*+1 *k*=1(7.7.4)

+ *n* max *eiJξ*(*n/D*)*.* 1*≤i≤m*

P*h* Since*k*=1*bk≤ σm*, the same argument as above shows that

X *h* *m* !

*Fh*(*s*) := *−s* log *|φ* *′*

(0)*|− bk−* (max*ei*)*Jξ*(*s*)
*i*=1 *k*=1

(*n*)
has negative derivative and hence *h*(*ψD*) is a decreasing function in *n*. For *n/D < ξ* and *n/D ∈* [*uh,uh*+1], we have

X*r* ! X *h* !

(*n*) *′*
*h*(*ψD*) = *−n*log *|φ* (0)*|* + *D O*(1) *· O*(1) + *ukbk*+ *bkn.* *k*=*h*+1 *k*=1 P*h* *′* (*n*) Since*k*=1*bk≤ σm<* log *|φ* (0)*|*, we conclude that *h*(*ψD*) is a decreasing function. Thus we obtain (7.7.3), giving a proof of Theorem7.0.1free of appeal to the Shidlovsky type theorems from § 3.2, but under the stronger assumption that log *|φ* *′*

(0)*| > σm*+ max
*m* *i*=1(*ei*). In particular, in a manner free of any of the refer- ences in § 3, these remarks already suffice for proving Theorem2.5.1except for the clause that *|φ* *′*

(0)*| > e* max(*σm,τ*(b))
can be relaxed to *|φ* *′*

(0)*| > e* *σ* *m*when the *f*
*i*are *a priori* supposed holonomic.

7.7.5. *Discussion for the* e = 0 *case of Theorem7.1.6.* As the behavior of the function *Jξ*is the main obstacle to devising a clean proof of our general holonomy bounds not relying on functional bad approximability theorems for holonomic func- tions, and since we do not logically need an alternative proof for any of our appli- cations, we are content (still in the context of explaining how to bypass § 3.2) for Theorem7.1.6with demonstrating how to handle the case e = 0 and under the seemingly mild extra condition that  P P   *L· L − Lr*
*k· L* + *αk*log *|φ* *′r* *k*

(0)*|−* *h* <u>j=1</u>
(*k*) *b* *j−* *r* <u>j=h(k)+1</u>*ujbj*
 *m ≥* max *′* *,* 0*≤k≤l*  log *|φ* (0)*|− σm*

(7.7.6) where, for a given *k*, we pick the *h*(*k*) with *αk∈* [*uh*(*k*)*,uh*(*k*)+1), and we recall the convention *α₀* = 0. In other words, we will show without appealing to § 3.2 that when e = 0 and under the conditions of Theorem7.1.6, at least one of the dimension bounds (7.1.8) or  P P   *L· L − Lr* *k· L* + *αk*log *|φ* *′r* *k*

(0)*|−* *h* <u>j=1</u>
(*k*) *b* *j−* *r* <u>j=h(k)+1</u>*ujbj*
 *m ≤* max *′* 0*≤k≤l*  log *|φ* (0)*|− σm*

(7.7.7) is in place. In practice, we have always found that the inequality (7.7.7) is already implied by the contrapositive of the condition inequality (7.1.8), in which case the conclusion (7.1.8) certainly follows. For *n/D ∈* [*αk,αk*+1]*∩*[*uh,uh*+1] (here *h* does not need to be *h*(*k*) defined above), the proof of Theorem7.1.6shows that

|h|r||
|---|---|---|
|j||j j|
|j=1|j=h+1||

X X

(*n*) *′*
*h*(*ψD*) = *−n*log *|φ* (0)*|− n*log*rk*+ *D*(*L· Lr*) + *n b* + *D u b,* (7.7.8)

which, if viewed as a piecewise linear function in *s* = *n/D*, is continuous on *s ∈* [0*, ∞*). The local minima can only occur at points of the form *s* = *αk*, or over a

line segment of slope 0. But for *n/D ≥ m* we use as archimedean height evaluation bound

(*n*) *′*
*h*(*ψD*) = *−n*log *|φ* (0)*|* + *D*(*L· L*) + *nσm,* which decreases monotonically in *s* = *n/D*. Now to show (7.7.3), which as in (7.7.1) suffices to bypass the appeal to § 3.2in our analysis in § 7.4, it is enough to check that (*mD*) (*αkD*) *h*(*ψD*) *≤* min *h*(*ψD*); 0*≤k≤l* (*αkD*) here as *αkD* might not be an integer, by a slight abuse of notation, *h*(*ψD*) means replacing *n* in (7.7.8) by *αkD*. This unfolds to the definition of the condition (7.7.6).

7.7.9. *Discussion for Theorem7.1.13.* Under the conditions *ξ > u₁ ≥* 1*, b₁ >* log *R ≥* 0*,* log *|φ*
*′*

(0)*| > σm*+ max *ei,*
1*≤i≤m* (7.7.10) Γ(log *R,r,λ,µ*) *≥ u₁* log *R,*

we show independently of § 3.2that at least one of the dimension bounds (7.1.14) or P *r* <u>T (φ;r,λ,µ) −j=1ujbj</u> *m ≤* *′* (7.7.11) log *|φ* (0)*|− σm−* (max₁*≤i≤mei*)*Jξ*(*m*) is in place. In the practical situations of many applications, usually (7.7.11) is expected to be a smaller bound than (7.1.14). This applies for example to our proof of TheoremAvia Example7.5.9, where the conditions (7.7.10) are met, and the right-hand side of (7.7.11) is negative, whereas the holonomy bound of (7.1.14) is at *∼* 13*.*8527.

(*n*) (*n*)
Let *h∞*(*ψD*) and *h*fin(*ψD*) denote the respective main terms of our bounds

(*n*)
on *h*(*ψD*), given in (7.5.5), (7.5.4), and (7.5.6) (for the archimedean estimates), and (7.3.13) and (7.3.11) (for the finite estimates), according to the various cases

(*n*)
in dependence on *n/D*. In these notations we have *h*(*ψD*) continuous in *s* := *n/D*, and hence again we only need to ensure (7.7.3). In the case at hand, our assumptions imply *m ≥* max*{χ₁,ξ,u₁,...,ur}*. For *n ≥ mD*, we derive for the left-hand side of (7.7.3):

(*n*) *′*
*h*(*ψD*) = *−n* log *|φ* (0)*|− σm−* max *eiJξ*(*n/D*) + *DT*(*r,λ,µ*)*.* 1*≤i≤m*

(*n*)
By the same analysis as in § 7.7.1, we derive that *h*(*ψD*) is a decreasing function of *n* in the range *n ≥* max*{ξ,χ₁}D*; therefore for *n ≥ mD*, we have

(*n*) (*n*)
*h*(*ψD*) *≤* min *′* *h*(*ψD*)*.* max*{ξ,χ₁}D≤n <mD*

It remains to consider the range *n* *′* *<* max*{ξ,χ₁}D*. If *ξ > χ₁*, then for *s* *′* := *n* *′* */D ∈* [*χ₁,ξ*] *∩* [*uh,uh*+1], we have

||||
|---|---|---|
|h|r||
|j||j j|
|j=1|j=h+1||

  X X

(*n*) *′* log*′* +  
*h*(*ψD*) = *−n |φ* (0)*|− b D T* (*r,λ,µ*) + *u b,*

(*n*) *′*
and therefore *h*(*ψD*) is a decreasing function in *s* in the range [*χ₁,ξ*]; continuity the gives

(*n*) (*n*)
*h*(*ψD*) *≤* min *′* *h*(*ψD*)*.* *χ₁D≤n <mD*

Next we take up the range *ξ ≤ s* *′* *< χ₁*. Here we have for *s* *′* *∈* [*uh,uh*+1],   *′*X *h*

(*n*) *′* 
*h*(*ψD*) =*n −*log*R* + *bj*+ max *eiJξ*(*n/D*) 1*≤i≤m* *j*=1   X*r* + *D*Γ(log *R,r,λ,µ*) + *ujbj**.* *j*=*h*+1

*′* (*n* *′* ) Since *u₁ < ξ*, we have *h ≥* 1 for these *n* and then *h*(*ψD*) is an increasing function of *s* *′* due to our assumption log *R < b₁* (while, by definition, *Jξ≥* 0). We continue: for *u₁ ≤ s* *′* *<* min*{ξ,χ₁}* (if *u₁ > χ₁*, then this set is empty and move on to the next case below), we have (the *h* in the formula may vary depending on *s* *′* as above)   *′*X *h*X*r*

(*n*) *′*
Γ(log  *h*(*ψD*) = *n* (*−*log*R* + *bj*) + *D R,r,λ,µ*) + *ujbj,* *j*=1 *j*=*h*+1

also an increasing function of *s* *′*. For *χ₀ ≤ s* *′* *<* min*{u₁,χ₁}*,   *′*X *r*

(*n*) *′*
Γ(log  *h*(*ψD*) = *−n ·* log*R* + *D R,r,λ,µ*) + *ujbj,* *j*=1

is a decreasing function of *s* *′* due to our assumption log *R ≥* 0. Finally, for 0 *≤ s* *′* *< χ₀*, we have   *′*X *r*

(*n*) *′ r ′*
*h*(*ψD*) = *D −λ*(*s*) *− µs* + *ujbj.* *j*=1

(*n* *′* ) Recall that *λ >* 0. If *µ >* 0, then *h*(*ψD*) is a decreasing function. If *µ ≤* 0, the critical point *s₀* satisfies that 1*/*(*r−*1) 1*/*(*r−*1) <u>−µ log R − µ</u> *s₀* = *≤* = *χ₀,* *rλ rλ* (*n* *′* ) under our assumed conditions; therefore *h*(*ψD*) is an increasing function on [0*,s₀*] and a decreasing function on [*s₀,χ₀*]. The above discussion shows that

(*n*) (0) (*u₁D*) (*mD*)
min *′* *h*(*ψD*) = min*{h*(*ψD*)*, h*(*ψD*)*, h*(*ψD*)*}.* 0*≤n ≤mD* Since   X*r*X*r*

(0) (*u*1 *D*)
Γ(log  *h*(*ψD*) = *D ujbj, h*(*ψD*) = *−u₁D*log*R* + *D R,r,λ,µ*) + *ujbj,* *j*=1 *j*=1

(0) (*u₁D*)
we have *h*(*ψD*) *≤ h*(*ψD*) due to the assumption Γ(log *R,r,λ,µ*) *≥ u₁* log*R*. In upshot, the requisite inequality (*mD*) (*n* *′* ) *h*(*ψD*) *≤* min *′* *h*(*ψD*) 0*≤n <mD*

(*mD*)P*r* boils down to securing that *h*(*ψD*) *≤ Dj*=1*ujbj*, which is equivalent to P*r* <u>T (r,λ,µ) −j=1ujbj</u> *m ≥* *′* *.* log *|φ* (0)*|− σm−* (max₁*≤i≤mei*)*Jξ*(*m*)

In other words, we have either proved (7.7.3) and hence (7.1.14) holds, or else (7.7.11) holds.

8. The finer holonomy bound with the Bost–Charles integral
This section combines the measure concentration input of § 6with the Bost– Charles refinements of § 7to give the most accurate general holonomy bound of all the theorems worked out in our paper. The added strengthening turns out to be zero for the particular applications to TheoremsAandC, and the theorem becomes somewhat complicated to state, nevertheless we hope that the principle of the abstract refinement could be useful in future applications of our holonomy bounds. The theoretical improvement from adding high-dimensional methods to the Bost– Charles calculus is, as far as we were able to tell in the framework of § 2, reflected only in the denominator term *τ*(b; e). It is inevitable to ask which of the growth in- tegrals in § 6versus § 7is the smaller. In § 8.1, we present a proof by Fedor Nazarov that the Bost–Charles integral is strictly better than the rearrangement integral. This, in particular, implies that Theorem7.6.4is more precise than Theorem6.0.2, granting our heuristic Remark7.6.7, and at least as far as the stated denominator is concerned in the latter theorem. (Remark6.6.15indicates that the multidimen- sional proof in § 6can go further than § 7in the general denominator aspect, and at least as far as our choice of treatment in the present section § 8.) Remark8.1.17 further down in this section suggests that the difference in the archimedean growth terms is usually very small, implying that little is to be lost from working with the rearrangement integrals. For purposes of sampling and testing the holonomy bounds with different maps *φ*, the latter integrals have the practical advantage to allow for faster and more reliable numerical computations. We now proceed to formulating our unifying theorem. The following sums up the sharpest³² of all the holonomy bounds we prove in this paper.

Theorem 8.0.1. *We relax all assumptions on the denominators in Theorem6.0.2,* *and allow for an arbitrary denominators matrix* b *∈ Mm×r*(R*≥*0) *with nonnegative* *coefficients. Define*

*♭♭*<u>1</u> *τ* (b) := lim sup lim sup lim sup Den*N*(b*,ϵ,d,ε*)*,* *ϵ→*0*,ε→*0 *d→∞dN →∞* <u>2</u> X (8.0.2) Den*N*(b*,ϵ,d,ε*) := max #*{*(*j,h*) : *k ≤ bij,h· nj},* *N* n*∈Pεd*(*N*)*,*i*∈Vmd*(*ϵ*) *k∈*N*>*0

*where* (*j,h*) *runs through {*1*,...,d}×{*1*,...,r}, the set Vm*
*d*

(*ϵ*) *⊂ {*1*,...,m}*
*d* *is* *defined as*

*Vm* *d*

(*ϵ*) := i *∈{*1*,...,m}*
*d* : *∀i₀ ∈{*1*,...,m},*

*d/m − ϵd <* #*{*1 *≤ j ≤ d | ij*= *i₀} < d/m* + *ϵd,*

32Possibly up to considering other *φ* in addition to *φr*, as in Theorems6.0.2or7.1.13. Such variations are straightforward to incorporate as well, but we refrain from doing this here.

*and Pεd*(*N*) *⊂* [0*,N*] *d* *∩* Z *d* *denotes the subset of those* n *for which the normalized* ([0*,*1)*,µ*Lebesgue) *discrepancy of {ni/N}* *d* *i*=1( *is ≤ ε.*) X*r* *Assume either that* log *|φ* *′*

(0)*| >* max max *bi,h,τ*
*♭♭*

(b) + *τ* *♯*
(e)*, or that*
1*≤i≤m* *h*=1 log*φ* *′*

(0) *>,τ* *♭♭*
(b) + *τ* *♯*
(e) *and all fiare holonomic.*
*Then we have* RR <u>T2</u> <u>log |φ(z) − φ(w)| µHaar(z)µHaar(w)</u> *m ≤* *′ ♭♭ ♯*

*.* (8.0.3)
log *|φ* (0)*|−* (*τ* (b) + *τ* (e))

*Further, for any subradii sequences* 1 = *rl> rl−*1*> ··· > r₀ >* 0 *as in Theo-* *rem7.1.6and using the Bost–Charles characteristic T*b *of Definition7.1.2, we have* RR <u>1</u> P*l* <u>(Tb(r</u> <u>k</u> <u>,φ)−Tb(rk−1,φ))</u> 2 <u>T</u>2 <u>log |φ(z) − φ(w)| µ</u>Haar<u>(z)µ</u>Haar<u>(w) −</u> <u>m k=1 log rk−log rk−1</u> *m ≤* *′ ♭♭ ♯* *.* log *|φ* (0)*|−* (*τ* (b) + *τ* (e)) (8.0.4) *Moreover, if the s* *∗* *hfor the given {rk} are defined as in Theorem7.6.4then we* *have* RR P *l−*1 *∗* <u>T2</u> <u>log |φ(z) − φ(w)| µHaar(z)µHaar(w) −h=0sh· (T</u>b<u>(1,φ) − T</u>b<u>(rh,φ))</u> *m ≤* *′ ♭♭ ♯* *.* log *|φ* (0)*|−* (*τ* (b) + *τ* (e)) (8.0.5)

Remark 8.0.6. We observe that P *τ* *♭♭*

(b) *∈* [0*, ∞*) by definition. More precisely, we
*♭♭ r m* have the trivial bound *τ* (b) *≤h*=1max*i*=1*{bi,h}*. For the denominator matrices b of the form considered throughout §§ 6–7, we have *τ* *♭♭*

(b) = *τ* *♭*
(b). Indeed, writing *t* for the continuous limit of the discrete
variable *k/N*, we have in the setup of Theorem6.0.2 *τ* *♭♭*

(b) bounded above by
  

|r|||
|---|---|---|
|h=1 ϵ,ε→0|d→∞|n∈P (N ),i∈V|
|r|b|r|
|h=1|0|h=1 h|

X  <u>1</u>  <u>2</u> X  lim sup lim sup lim sup max #*{*(*j,h*) : *k ≤ bij,h· nj}*  *dN →∞* *Nεd md*(*ϵ*)  *k∈*N*>*0 X Z *h* X <u>b</u> <u>hu²</u> *≤* 2 min*{*1 *− uh/m,*1 *− t/bh} dt* = *b −* 2 <u>h</u> = *τ* *♭*

(b)*,*
*m*

where the inequality stems from the observation that the restriction to the *balanced* i (meaning: each *i₀ ∈{*1*,...,m}* occurs with the same asymptotic frequency 1*/m*) supplies the upper bound constraint 1 *− uh/m* in the integrand on the second line, while the restriction to the *balanced* n (meaning: the components set *{nj}* takes asymptotically the uniform distribution on [0*,N*]) supplies the upper bound constraint 1 *− t/bh*in that integrand. Moreover, equalities are reached in the case where both n and i are arranged in non-decreasing order: *n₁ ≤ ··· ≤ nd*and *i₁ ≤ ··· ≤ id*. This proves that *τ* *♭♭*

(b) = *τ* *♭*
(b) under the standing assumptions
throughout § 6and § 7. (See also Lemma6.6.7and Remark6.6.14.) *△*

Example 8.0.7. Here is a simple example to illustrate that, for a given b, if one lets b *′* range over all arrays which dominate b *′* *≥* b coefficient-wise and which additionally meet the constraints of Theorem6.0.2, the inequality in *τ* *♭♭*

(b) *≤ τ* *♭* (b *′* )
can be strict. Consider b = [0*,*1*,*2] t. In order to use *τ* *♭*, the optimal choice of b *′* is to take b *′* = [0*,*2*,*2] t and we have *τ* *♭* (b *′* ) =. On the other hand, we have *τ* *♭♭*

(b) = =.

Indeed, writing *t* := *k/N*, we have:

|Z||Z|
|---|---|---|
|1||2|
|2/3||4/3|
|♭ ′|2||
||0||

Z2*/*3Z4*/*3 ! *♭♭*2 1 1 *t* *τ* (b) = 2 *dt* + 1 *− t* + *dt* + *dt* + 1 *− dt.* 03 313 2

This is to be compared with Z <u>2 t</u> *τ* (b) = 2 min*,*1 *− dt.* 3 2 To explain the difference between two formulas, we notice that in the range *t ∈* [2*/*3*,*4*/*3], for every n to be considered in the definition of *τ* *♭♭*

(b), there are at most
(max*{*0*,*1 *− t}* + *o*(1))*d* among the *nj*with *ij*= 2 (corresponding to *b₂,*1= 1) to contribute to *{*(*j,*1) *| k ≤ n}*, and there are at most (1*/*3 + *o*(1))*d* among the *nj* with *ij*= 3 (corresponding to *b₃,*1= 2) to contribute to *{*(*j,*1) *| k ≤* 2*n}* and both bounds can be reached with suitable choice of n. *△*

8.1. Comparison of the Bost–Charles and the Rearrangement integrals. This section, due entirely to Fedor Nazarov, treats the clean comparison of the two integrals — beneath the empirical observation that they are practically the same in the situations we encounter in § A, as well as in practice for most of the multivalent cases. This theorem strictly speaking is not used for any of our proofs in the paper, and hence it can be omitted on a first (and on a second) reading. Basic Remark 8.1.1. As the considerations that follow rely on the potential theory in the plane, consider first the easier situation on the simplest of all the Lie groups: the circle T. The integrable function *G*(*z*) := log
*|*1*−* <u>1</u> *z|*, *G* : T *→* R *∪{∞}* has the nonnegative Fourier coefficients  Z Z  0*,* if *n* = 0; *G* b(*n*) := *G*(*z*)*z−nµ* Haar(*z*) = *z* *−n* log *µ*Haar(*z*) = <u>1</u> <u>1</u>

T T*|*1 *− z|*  2*|n|,* if *n ̸*= 0*.*

(8.1.2) By the general Bochner theorem, the positivity of the Fourier transform implies that *G*(*z* RR ) is a positive-definite function on the locally compact abelian group T: that is, T2 *G*(*zw* *−*1 ) *ν*(*z*)*ν*(*w*) *≥* 0 for all *reasonable* signed measures *ν* on T. *Reasonable* here may be taken to mean R *ν* = *ν* + *− ν* *−* with finite positive measures *ν* *±* satisfying T *Gν* *±* *< ∞*. For any such signed measure *ν*, this computation shows more precisely that ZZ <u>1</u> *I*(*ν*) := log *ν*(*z*)*ν*(*w*) T2 *|z − w|* ZZ X 2 (8.1.3) <u>1 |νb(n)|</u> = log *−*1 *ν*(*z*)*ν*(*w*) = *≥* 0*,* T2 *|*1 *− zw |* *n∈*Z∖*{*0*}* 2*|n|*

where manifestly the equality holds if and only if the Fourier transform *ν*b is a scalar multiple of the Dirac mass at 0 *∈* Tb = Z, and that in turn is the case if and only if *ν* is a scalar multiple of the Haar measure *µ*Haar. This reflects the basic potential theory on the circle. On the circle *|z|* = *R* of arbitrary radius, the left-hand side of (8.1.3) scales by the R2 additive summand (log*R*) *ν*, and so whereas for *R >* 1 the inequality (8.1.3) is false for arbitrary measures *ν* supported by that circle, R it continues to be in place for the measures that are *balanced* in the sense that *ν* = *ν*(C) = 0. As the

logarithmic kernel is also invariant under additive translations, the latter remark continues to hold for balanced measures carried by any circle in C. *△*

As we review next, the positivity of the energy integral is a completely general fact about balanced measures on C.

8.1.4. *The energy principle.* In the Newtonian gravitational field created by a point mass at the origin 0 *∈* R
*n*, the potential energy function *U* : R *n* ∖ *{*0*} →* R is determined by the distributional Laplace equation X *n* <u>∂</u> 2 <u>U</u> ∆*U* := 2 = *−δ₀,* *i*=1 *∂xi*

namely as the fundamental solution *U* := *Un* 2 of that equation, where more generally it is useful to consider the *Riesz potential* [Rie38] defined by <u>n</u>   <u>Γ</u> <u>2</u> log <u>1</u> *,* for *n* = *α*;  <u>n</u> *α*2*π*2 *∥*x*∥* *Un*(x) :=<u>n−α</u>(8.1.5)   <u>Γ</u> <u>21</u>  *α* <u>α</u> <u>n</u>*n−α,* for *n > α >* 0*.* 2 Γ 2 *π*2 *∥*x*∥* pP *n n* Here, *∥*x*∥* :=*i*=1*x²i*is the Euclidean distance function in R. The gravi- tational potential *U* = *Un* 2 is rotationally invariant and defines a kernel function *k*(x*,*y) := *Un* 2 (x *−* y), which by definition is furthermore translationally invariant. For *n >* 2 this kernel is also positive-definite, by the fundamental formula of Frost- man and Marcel Riesz [ RR Rie38, § I.3], which generalizes the Dirichlet energy integral <u>1</u> *∥∇F ∥* 2 dvol, and is tantamount to the computation [Den50,Sch66,Lan72, 2 NS91] of the distributional Fourier transform of *Un* 2 : ZZ ZZ *I*(*ν*) := *k*(x*,*y)*ν*(x)*ν*(y) = *Un* 2 (x *−* y)*ν*(x)*ν*(y) Z R *×*R R *×*R (8.1.6) *n n n n*

1 2 = *Un∗ ν µ*Lebesgue*.* R*n* This is the spatial analogue of the energy formula (8.1.3) for the circle. To be more precise, this formula gives the strict positivity *I*(*ν*) *>* 0 of the energy of any nonzero compactly supported signed measure *ν* = *ν* + *− ν* *−* on R *n* expressible as the difference of two finite positive Borel measures *ν* + *,ν* *−* of finite energies *I*(*ν* + )*,I*(*ν* *−* ) *< ∞*. For the logarithmic kernel (the case *n* = 2, whose proper physical interpretation is rather in electrostatics on a plate), Riesz observed [Rie38, § I.4] that the analogy becomes almost perfect upon additionally requiring the signed measure *ν* to be *balanced*: *ν*(R²) = 0. The *energy principle* states that for balanced signed measures subject to the above regularity conditions (with the balancing condition being only required in the case *n* = 2), the energy *I*(*ν*) *≥* 0 is nonnegative, and equality holds if and only if *ν* = 0. This refines the uniqueness theorem for the equilibrium probability measure of a compact. The *n* = 2 case, which is the one of relevance to us, is treated in detail in [Hil62, Theorem 16.4.2].

8.1.7. *Fuglede’s inequality.* For completeness, we summarize the more general sit- uation due to Fuglede [Fug60] for non-balanced measures. This is a different gen- eralization of the *n* = 2 case, this time to the logarithmic kernel
*n*<u>Γ(n/2) 1</u> *k*(x*,*y) := *Un*(x *−* y) = *n/*2 log 2*π ∥*x *−* y*∥*

on R *n*. For this kernel, the analog of the energy formula (8.1.6) for the case of the balanced measures is also due to Riesz [Rie38, § I.4]: Z Z 2 *ν* = 0 =*⇒ I*(*ν*) = *Un* *n/*2 *∗ ν µ*Lebesgue*≥* 0*,* R*n*R*n* and more generally, Fuglede [Fug60, § 4] proves the sharp energy lower bound Z2 <u>an</u> *I*(*ν*) *≥* log *· ν* (8.1.8) *R*R*n*

for all signed measures *ν* on R *n* expressible as *ν* = *ν* + *− ν* *−* with *ν* *±* finite positive measures of convergent energy integrals *I*(*ν* *±* ) *< ∞* and having supp(*ν*) *⊆{∥*x*∥≤* *R}*, and with the optimal constant *an*being precisely    1 1 1  exp +*...* + +*,* for *n* even; 2 *n −* 4 *n −* 2 *an*:=   1 1 1  exp +*...* + + *−* log 2*,* for *n* odd*.* 1 *n −* 4 *n −* 2

The cases *a₁* = 1*/*2 and *a₂* = 0 (for the case *n* = 2 of relevance to us) are already in de la Vallee-Poussin [dlVP49, § 47]. In any case, (8.1.8) certainly implies the requi- site positivity *I*(*ν*) *≥* 0 for all (reasonable) *balanced* measures, and more generally, for all measures supported by a sufficiently small ball.

8.1.9. *Michelli’s criterion for positive-definite kernels.* A different generalization, for which we refer to [Mat97] and the references there, admits an arbitrary kernel of
*∞ n* <u>d</u> *n* the form *k*(x*,*y) = *U* (*∥*x *−* y*∥*), where *U* (*t*) *∈ C* (R*>*0) obeys (*−*1) *dt* *U* (*t*) *≥* 0 for all *n ≥ n₀*, and now the additional (“balancing”) constraints on the compactly R supported signed measure *ν* = *ν* + *−ν* *−* with *I*(*ν* *±* ) *< ∞* on R *d* being R*d* x m *ν*(x) = 0 for all m *∈* N *d* with *|*m*| < n₀*. The condition on R *U* (*t*) is equivalent to the existence <u>d</u> *n₀ ∞ −tu* of an integral representation for *dt* *U* (*t*) = 0 *e* d*α*(*t*) as a Laplace–Stieltjes transform of a *positive* Borel measure d*α* on R*>*0.

8.1.10. *Intersection pairing and signature.* Another way of informally summarizing this discussion³³ is to say that the infinite-dimensional quadratic form
ZZ *⟨µ,ν⟩* := *k*(x*,*y)*µ*(x)*ν*(y) R*n×*R*n*

has one ‘*−*’ sign on the space of *reasonable* (non-balanced) signed measures on R *n*. For the case *n* = 2 of relevance to the rest of § 8.1, it could be interesting to know if a more precise connection could be drawn to the arithmetic Hodge index formula in Arakelov theory and the computations in [BC22, § 5] that led to the Bost–Charles double integral. Is there a proof of Nazarov’s inequality (Proposition8.1.13below) that works directly into the arithmetic intersection theory framework of [BC22]? A basic remark in the algebraic model is that for any two line bundles *L,M* on a polarized normal projective algebraic surface, if (*L.L*)=(*M.M*) and deg*L* = deg*M*, then (*L.L*) *≤* (*L.M*) following from the Hodge index theorem for the line bundle *L⊗M* *−*1.

33This is taking *n*0:= 1 in § 8.1.9if we are to include the more general kernels *k*(*x,y*) there. For arithmetic geometry, the case of relevance is *n* = 2 and the kernel *k*(*z,w*) = *−*log *|z − w|*.

8.1.11. *Nazarov’s inequality.* Consider now the case *n* = 2 as the complex plane R² *∼*= C. Then the rotation group is realized by the unitary transformations *ta*: *z 7→ az*, indexed by the circle points *a ∈* T, and our rotationally-invariant, positive- definite kernel is given by *k*(*z,w*) =
2 <u>1</u> *π* log *|z−* <u>1</u> *w|* on the C-linear space of balanced signed measures on C with the regularity conditions we described. We consider a non-constant continuous function *φ* : T *→* C, and for any *a ∈* T we apply the energy principle *I*(*ν*) *≥* 0 to the balanced signed measure *ν* = *νa*:= *φ∗*(*µ*Haar) *−* *t* *∗* *a* *φ∗*(*µ*Haar). As the kernel *k*(*z,w*) is symmetric and rotationally invariant, the resulting inequality rewrites as ZZ ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) *≤* log *|aφ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*)*,* T² T² (8.1.12) for any *a ∈* T, and with equality holding if and only if *νa*= 0. Integrating over *a ∈* T we get:

Proposition 8.1.13 (Nazarov). *For any continuous function φ* : T *→* C*,* ZZ ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) *≤* log max (*|φ*(*z*)*|, |φ*(*w*)*|*) *µ*Haar(*z*)*µ*Haar(*w*) T² T² Z1 = 2*t ·* (log *|φ*(*e²* *πit* )*|*) *∗* *dt,* 0

*where g* *∗* *denotes the increasing rearrangement* (2.4.1) *of a continuous function* (0*,*1) *→* R*. Furthermore, equality holds if and only if φ*(*z*) = *cz* *m* *for some c ∈* C *and m ∈* Z*.*

*Proof.* Using the Poisson formula Z log *|ax − y| µ*Haar(*a*) = log max (*|x|, |y|*) T R in the termwise integration T *I*(*νa*) *µ*Haar(*a*) *≥* 0 of (8.1.12). The equality requires *ν* *a*= 0 for almost all *a ∈* T, hence that *φ∗*(*µ*Haar) is rotationally-invariant, and hence that the supporting loop *φ*(T) *⊂* C is rotationally-invariant and therefore a centered circle, and that *φ* *∗* (*µ*Haar) is a scalar multiple of the Haar measure of that circle. □

In particular, we get a clean proof that the Bost–Charles integral is always strictly majorized by the doubled Nevanlinna characteristic that we have in [CDT24] (and not merely by the slightly larger doubled Ahlfors–Shimizu characteristic Z p log 1 + *|φ|*2*µ*Haar T

noted in [BC22, Prop. 5.4.5], which is a more basic estimate following simply by the trivial pointwise inequality *|x − y|* 2 *≤* (1 + *|x|* 2

)(1 + *|y|* 2 )):
Corollary 8.1.14. *Every continuous function φ* : T *→* C *satisfies* ZZ Z log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) *≤* 2 log + *|φ| µ*Haar*.* T² T

Figure 8.1.15. The plots of the Rearrangement (in solid) and the

Bost–Charles integrals (dashed) for the bivalent function R *φr*(*z*) = (*rz*) *−* (*rz*) 2. Above them (dotted), the plot of 2 T log + *|φr| µ*Haar.

Example 8.1.16. Consider the function *φr*(*z*) := *rz −* (*rz*) 2 with the varying radius *r*. For *r ≥* 1, the Bost–Charles integral amounts to ZZ Z +<u>r</u> log *|φr*(*z*) *− φr*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) = 2 log*r* + log *µ*Haar(*z*) T2T1 *− rz* <u>1 1</u> = 2 log*r* + + 2
+*....*
*πr* 72*πr* In comparison, a computation reveals the rearrangement integral as the explicit function Z1 2*πit ∗*<u>1</u>2 2*t ·* (log *|φr*(*e*)*|*) *dt* = 2 log*r*+ 2 8 Li₃ (1*/r*) *−* Li₃ 1*/r* 02*π* <u>4 4</u> = 2 log*r* + 2 + 2
+*....*
*π r* 27*πr* The comparison is pretty tight for most values of *r*, as illustrated by Figure8.1.15. In contrast, the Nevanlinna characteristic upper bound by Z Z 2 log + *|φr| µ*Haar= 2 log + *|z − z²| µ*Haar(*z*) T *|z|*=*r* *√* <u>5 + 1</u> = 4 log*r* when *r ≥* 2 is quite crude. *△*

Remark 8.1.17. The asymptotic equivalence of the two growth characteristic integrals at a “big” radius *|z|* = *r* (as observed in Example8.1.16and Figure8.1.15) seems to be a fairly general feature that reflects the near-rotational invariance of the *φ∗*pushforward of the uniform measure *µ*Haarof the expanding circle *|z|* = *r*, considering the proof of Proposition8.1.13via the slice-by-slice inequality (8.1.12). An example “in action” is in our proof of TheoremCin § 14.5. In this situation, the

Bost–Charles integral (A.6.1) compares with the rearrangement integral (A.6.3) as follows: ZZ Z1

9*.*963 *∼* log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z,w*) *≤* 2*t ·* (log *|φ*(*e²*
*πit* )*|*) *∗* *dt ∼* 9*.*972*,* T² 0

an improvement on the order of merely a tenth R of a percent. (In contrast, the Nevanlinna characteristic quantity 2*T* (*φ*) = 2 T log + *|φ| µ*Haarfrom (B.0.1) is in this case as big as *∼* 14*.*08.) Another example of this kind can be seen by comparing the upper bounds occur- ring in the two proofs of TheoremAcoming from Theorem6.0.2and Theorem7.6.4 respectively. The proof via Theorem6.0.2(with two division points, see § 13) gives a bound in terms of rearrangement integrals of the form *m <* 13*.*731. On the other hand, Theorem7.6.4gives a bound in terms of arithmetic intersection numbers which are expressible as integrals which are slight generalizations of the Bost–Charles integrals (see Lemma7.4.5). With an analogous choice of division points, this leads to the bound *m <* 13*.*679 (see Example7.6.8, in particular Equa- tion7.6.9), an improvement of less than half a percent. This comparison is not literally an example of Proposition8.1.13because of the slightly modified forms of both the integrals and the bounds arising from the convexity argument. However, it accurately reflects the amount of improvement between the rearrangement integrals and Bost–Charles integrals that we observed numerically without convexity. *△*

8.2. Proof of Theorem8.0.1. We firstly prove (8.0.4), which contains (8.0.3) as a special case. We will discuss at the end how to modify the proof to get (8.0.5). For the following, we fix an *ϵ >* 0 and the number of variables *d*. Only at the end of the proof we will let, firstly, *d → ∞*, followed by *ϵ →* 0. To compare to § 6and (6.0.10), we remark that the bounds in Theorem8.0.1only have *τ*
*♭♭*

(b) in
the denominator using a high dimensional equidistribution feature, while the other terms are the same as those in the one dimensional bounds in § 7. Therefore, to prove Theorem8.0.1, we only need to incorporate the feature of a balanced index Q*d* i = (*i₁,...,id*) in*j*=1*fij*(*xj*), while we do not need an equidistributed degree k in x k as in § 6.2. This motivates the following choice for the Euclidean lattice to underlie our auxiliary evaluation module.

8.2.1. *The Euclidean lattice.* Consider the free Z-module
M *ED* := *f*i(x) Z[1*/x₁,...,*1*/xd*]*≤D,* (8.2.2) i*∈Vmd*(*ϵ*)

where we recall that *Vm* *d*

(*ϵ*) *⊂{*1*,...,m}*
*d* is defined (depending on the fixed small positive constant *ϵ*) as

*Vm* *d*

(*ϵ*) = i *∈{*1*,...,m}*
*d* : *∀i₀ ∈{*1*,...,m},*

*d/m − ϵd <* #*{*1 *≤ j ≤ d | ij*= *i₀} < d/m* + *ϵd*;

Q*d* and, as usual, *f*i(x) :=*j*=1*fij*(*xj*). Here, Z[1*/x₁,...,*1*/xd*]*≤D*denotes the free Z-module consisting of integer polynomials in 1*/x₁,...,*1*/xd*, all of whose partial degrees — with respect to each 1*/xj*— are at most *D*.

By construction, rank *ED* = (*D* + 1) *d* *·* #*Vm* *d*

(*ϵ*). By Theorem4.2.1(actually, the
weak law of large numbers suffices here), we have

<u>#Vm</u> *d*

<u>(ϵ) rank ED</u>
lim *d* = 1*,* thus lim lim *d d* = 1*.* *d→∞ m d→∞ D→∞ m D* In order to endow *ED* with the suitable norm, we consider the smooth pro- jective arithmetic scheme *X* := (P¹Z) *d* and the natural very ample line bundle *L* := *⊗* *d* *j*=1pr *∗* *jO*(1) on *X*, where pr*j*: *X →* P¹Zdenotes the projection onto the *j*- th component. Then we can identify Γ(*X,L* *⊗D* ) with Z[1*/x₁,...,*1*/xd*]*≤D*, where *xj*:= *Yj/Zj*is an affine coordinate of the *j*-th P¹Z= Proj Z[*Yj,Zj*]. Recall that we are given a holomorphic map *φ* : (D*,*0) *→* (P¹(C)*,*0), where “0” can mean *xj*= 0 for each copy of P¹Cin *X*C. The Bost–Charles metric from § 7.3.1 is thus defined using *φ* on every factor pr *∗* *jO*(1). This induces a Hermitian line bundle structure *L* = (*L, ∥·∥L*) on *L*, and in turn, as in § 7.3.3, a Euclidean lattice *⊗D* 1 *d* Γ*L*2 *X,ν*; *L* after we fix a smooth probability measure *ν* on (P) (C). The choice of *ν* is immaterial to the proof, since *D →∞* for the fixed *ν* and we only need to study the asymptotic leading order term given by the arithmetic Hilbert–Samuel d *⊗D* formula for deg Γ*L*2 *X,ν*; *L*. For concreteness, we pick *ν* to be the smooth measure ^ *d* <u>−1</u> *d* <u>dz₁ ∧···∧ dzd∧ dz¯1∧···∧ dz¯d</u> *√* *ν* := pr *∗* *jω*FS= Q*d* 2*π* (1 + *|z* *j* *|* 2 ) 2 *j*=1 *j*=1 *√* with *ω*FS= 2 <u>−</u> *π* <u>1</u> (1+ <u>dz</u> *|* <u>∧</u> *z* <u>d</u> *|* 2 <u>z¯</u> ) 2being the Fubini–Study form on P¹(C). Then, as in § 7.3.3, *⊗D* the Euclidean norm *∥·∥* on Γ *X,L* is defined by sZ

*∥s∥* := *∥s∥* <u>2</u> *L* *ν.* (8.2.3) *X*(C)

Just as in § 7.3.3, we take the orthogonal direct sum (8.2.2) of the Euclidean lattices Z[1*/x₁,...,*1*/xd*]*≤D∼*= Γ(*X,L* *⊗D* ) *⊂* Γ *X,L* *⊗D* R *⊗D* induced from the above norm (8.2.3) on Γ *X,L*. We use *ED* = (*ED, ∥·∥*) to denote this Euclidean lattice.

8.2.4. *Arithmetic degree.* The asymptotic calculation of the arithmetic degrees of direct images to Spec Z is the subject of the arithmetic Hilbert–Samuel formula: Lemma 8.2.5. *As D →∞, we have the following asymptotics of arithmetic de-* *grees:* deg Γ d *L*2 *X,ν*; *L* = *O*(1) *· O*(1) *D*
*d*+1 + *o*(*D* *d*+1 )*,* *⊗D* <u>d</u> 2 <u>d#V</u> *d*

<u>(ϵ)</u>
(8.2.6) deg d *ED* =<u>m</u>*O*(1) *· O*(1) *Dd*+1+ *o*(*Dd*+1)*.* 2 *⊗D* *∼ d* 1 *⊗D* *Proof.* As Euclidean lattices, Γ(*X,L*) = *⊗j*=1Γ PZ*, O*(1), where the norm

1 *⊗D* 2 on each factor Γ PZ*, O*(1) is the *L*-norm using the Hermitian line bundle

*O*(1) and the Fubini–Study form *ω*FSon P¹(C). Therefore, by Lemma7.2.7, we have

deg Γ d *X,L* = *d*(*D* + 1)*d−*1deg Γ d P¹ Z*, O*(1)*.* *⊗D ⊗D*

Now the first assertion follows from the arithmetic Hilbert–Samuel formula (7.3.4). The second assertion follows from the first one by (7.2.4)). □

Remark 8.2.7. A proof of this calculation is also a consequence of the general arithmetic Hilbert–Samuel formula in Krull dimension *d* + 1. In [Zha95, Theo- rem 1.4], the Hilbert–Samuel formula is proven for an arithmetic variety of any dimension and an ample Hermitian line bundle with smooth metric of pointwise non-negative Chern form. Using the idea in [Bos99, §5] and [BC22, §§3–4], the same formula continues to hold for an ample line bundle with a *C* b∆ Hermitian metric of pointwise non-negative Chern form over an arithmetic variety of any dimension. Thus we may also deduce Lemma8.2.5directly from the arithmetic Hilbert–Samuel formula for (*X,L*): *d*+1 deg Γ d *L*2 *X,ν*; *L* = *D* *d*+1 + *o*(*D* *d*+1 )*.* *⊗D* <u>L</u> (*d* + 1)! *d*+1 *d*+1 Here, *L* denotes the arithmetic self-intersection number b*c₁*(*L*)*.*[*X*]. In our situation, we write *L* = *⊗* *d* *j*=1pr *∗* *jO*(1), and expand the self-intersection number by multilinearity. The only nonzero terms come from crossing all but one of the pr *∗* *jO*(1) factors once and the remaining pr *∗* *jO*(1) factor twice. By the projection formula, that gives us

*d*+1 *d* + 1 *L* = *d* (*d −* 1)! *O*(1) *· O*(1)*,* 2

and we recover Lemma8.2.5by this perspective also. *△*

8.2.8. *Evaluation filtration.* Writing *X* := *X*Q, we can identify Spf QJxK = *X*b₀, giving in particular elements
*f* i= *f*i(x) *∈* Γ(*X* b₀*, OX* b 0 )*.*

The space Γ *X*b₀*, L* *⊗D* of global sections of *L* *⊗D* *|* *X* b 0 is then naturally identified with Γ *X*b₀*, L* *⊗D* = x *−D* QJxK =: *F*Q*,*

where x *−D* QJxK denotes the Q-vector space generated by the x k with *kj≥−D* for all 1 *≤ j ≤ d*. Thus *f*iΓ(*X,L* *⊗D* ) *⊂* Γ(*X*b₀*, L* *⊗D* ), and we have the injective evaluation map X *ψD*: *ED ,→ F*Q*,* (*Q*i)i*∈V* *m* *d*

(*ϵ*)*7→ f*i*Q*i*,* i*∈Vmd*(*ϵ*)
where *Q*i*∈* Γ(*X,L* *⊗D* ) and (*Q*i)i*∈V* *m* *d*

(*ϵ*)*∈ ED*.
Similarly to § 3.1.3, we filter *F*Qusing the total vanishing order and then the lexicographical ordering within every jet space:

(0) (n)
*F*Q= *F*Q*⊇···⊇ F*Q*⊇··· ,*

*d* (n) m where n *∈* N, and *F*Q:= SpanQ*{*x : n *≺* m + *D* or n = m + *D}*. Here, the total order *≺* on N *d* is defined in § 3.1.3, and for m = (*mj*) *d* *j*=1, we define m + *D* := (*mj*+ *D*) *d* *j*=1. The ordering *x₁,...,xd*of the variables used to define the lexicographical ordering is immaterial to the proof. In this *≺*-filtering notation, Q*d* *− ⊗D ⊗D* since*j*=1*xj D∈* Γ(*X,L*) is a generator of *L₀*, where we use *L₀* to denote the restriction of *L* to the Z-point x = 0, we observe that the x = 0 vanishing order ord₀(*g*(x)) of a *g*(x) *∈ F*Q= Γ(*X*b₀*, L* *⊗D* ) (as a regular section of *L* *⊗D* *|* *X* b 0, *−D* (0*,...,*0*,n*) not as a Laurent series in x QJxK) is at least *n* if and only if *g*(x) *∈ F*Q.

(n)
We also observe that *g*(x) *∈ F*Qif and only if either ord₀(*g*(x)) *> |*n*|* or else ord₀(*g*(x)) = *|*n*|* and the lowest lexicographical order term in the homogenous degree *|*n*|* part in *g* has an exponent vector m such that n *≺* m. (If here one prefers to think of *g* as a Laurent series in x *−D* QJxK rather than as a section of *L* *⊗D* *|* *X* b 0, one would have to shift all exponent vectors n to n *− D* in these statements.) As in § 3.1.3, we use n + to denote the successor of n under the total order

(n) (n + )
*≺*. The graded piece *F*Q*/F*Qis a one dimensional Q-vector space generated by the image of x n*−D* under the quotient map. The Euclidean lattice structure

(n) (n + )
on *F*Q*/F*Qis given by the free rank one Z-module generated by the image of x n*−D* and the Euclidean norm with *∥*x n*−D* *∥* = 1. Note that these Euclidean lattice structures on graded piece are all induced from the free Z-module *F* = x *−D* ZJxK and with the Euclidean norm that has *{*x m *}* m*∈*Z*d≥−D*for an orthonormal basis.

(*n*) *−*1 (*n*) (n)
Let *ED* := *ψDF*Q*∩ ED* denote the preimage of *F*Qin *ED* under *ψD*. Then *ψD*induces injective maps

(n) (n) (n
+ ) (n) (n + ) *ψD*: *ED /ED,→ F*Q*/F*Q*.*

(n) (n + ) (n) (n
+ ) into the one-dimensional Q-vector space *F*Q*/F*Q. Therefore rank *ED /ED ∈* *{*0*,*1*}* for all n *∈* N *d*. Let

*d d* (n) (n + ) *VD* := *{*n *∈* N *|* rank *ED /ED* = 1*}*

be the vanishing filtration jumps. We have #*VD* *d* = rank *ED*. In the next two subsections § 8.2.11and § 8.2.29, we provide an upper bound on

(n)
the local evaluation heights *hv*(*ψD*) at all *v ∈ M*Q. From the definition of the local

(n) (n + )
evaluation height, we need to consider an arbitrary (*Q*i)i*∈V* *m* *d*

(*ϵ*)*∈ ED* ∖*ED* and
then provide an upper bound on log *|c*n*|v−*log*∥*(*Q*i)i*∈V* *m* *d*

(*ϵ*)*∥ED,v*, where *c*ndenotes
n*−D* P the coefficient of x in *s* :=i*∈V* *m* *d*

(*ϵ*)*f*i*Q*i. Here, *|·|v*denotes the usual *v*-adic
norm on Q. P n
Definition 8.2.9. For a formal power series *F* (*t₁,...,td*) *∈ k*J*t₁,...,td*K =n*a*nt
over a field *k*, the *n* th *order jet* of *F* is the degree-*n* homogeneous polynomial *Jn*(*F*) *∈ k*[*t₁,...,td*](*n*)given by the sum of all the degree-*n* terms: X *Jn*(*F*)(*t₁,...,td*) := *a*nt n *∈ k*[t](*n*)*.* *|*n*|*=*n*

Remark 8.2.10. In earlier work [Bos01,Bos04] on the algebraization of higher dimensional formal-analytic arithmetic varieties, it sufficed to filter the auxiliary

evaluation module using only the total vanishing order at the point 0. That we use the finer filtration with one-dimensional quotients has two advantages:

(1)For the estimate of *hv*at an archimedean place *v*, using the product struc-
*d* ture of D *→X*(C), we have an easy “variable by variable” subharmonic estimate similar to [CDT21, Lemma 2.4.1]. This obviates the blowing- up method in [Bos01, §4.3.2], which gives an upper bound on the Mahler measure of the leading order jet polynomial *Jn*(*F*) *∈* Q[x](*n*), whereas the quantities that need to be estimated are the individual coefficients *c*nin that leading order jet. The discrepancy in these quantities is too sensitive in the dimension *d* = dim*X*Q, which is fixed in [Bos01] whereas we want to have *d →∞* at the end.

(2)The advantage for the *hv*estimate at a non-archimedean place *v* is crucial. Among all n with *|*n*|* = *n*, due to our specific construction of *ED*, we will
(n) *d*
have a much better estimate of *hvψD*under the condition that *{nj}j*=1 has asymptotically equidistributed components. Our complete filtration with including the lexicographical ordering allows us to take stock of this improvement. *△*

8.2.11. *Archimedean estimate.* Recall that by the same reduction argument as in the beginning of the proof of Lemma7.4.1, we may assume that *fi*(*φ*(*z*)) is mero- morphic on an open neighborhood of *|z|≤* 1, for all 1 *≤ i ≤ m*. For ease of notation, we use *|·|* to denote the usual absolute value *|·|∞*. The broader outline of the proof is similar to [Bos01, §4.3.3], with caveat the modi-
(n) n n+
fication we described in Remark8.2.10(1). Given *s ∈ ψD*(*ED* ∖ *ED*), we will follow [CDT21, § 2.4] in studying the *n* th (leading) order jet *Jn*(*φ* *∗*

*s*) (z) *∈* C[z](*n*)
*d* at the point z = 0 *∈* D. Here and in the following, we use the notation *n* := *|*n*|*, *d* and by a slight abuse of notation, we continue to denote *φ* : D *→X*(C) for the analytic morphism x *7→* (*φ*(*z₁*)*,...,φ*(*zd*)) given by *φ* : D *→* C diagonally on each factor. By extension of that notation, and in a manner unifying § 6and § 7.4, we consider for every r *∈* (0*,*1] *d* the analytic morphism *d d* *φ*r: D *→* C*,→X*(C)*,* z *7→* (*φ*(*r₁z₁*)*,...,φ*(*rdzd*))*.*

We will use the Poisson–Jensen formula to bound log *|c*<u>n|</u> in terms of the jet function, then relate the resulting bound to the Chern form of *L* by means of the Poincar´e– Lelong formula. We follow the notations in § 7.4, and we borrow from (7.1.7) the notation for the slopes *αk*. In addition, for each n *∈* N *d*, we define *r*(n) := (*r*(*n₁*)*,...,r*(*nd*)), where

*r ,* *k*if *t/D ∈* [*α ,αk k*+1)*,* *r*(*t*) := (8.2.12) 1*,* if *t/D > m.*

*d* Throughout this section, z = (*z₁,...,zd*) denotes the coordinate on D. We use *⊗D ≃ ⊗D d −D* the trivialization *L |*C*d −→ O*C*d* of *L* over ACgiven by x *7→* 1. Under this identification, *s/*x *−D* = *s ·* x *D* =: *G*(x) is naturally in Γ(*X*b₀*, OX*b 0 ) with van- ishing order *n*. Since our analytic *φr*(n)-pullback is defined by *xj*= *φr*(*nj*)(*zj*) = (*φ* *′*

(0) *· r*(*nj*))*zj*+ *O*(*zj*
2 ), we have by construction that *φ* *∗* *r*(n) *G* has z = 0 vanish- *′ n* Q*d* n ing order *n*, with *c*n*φ* (0)*j*=1*r*(*nj*) z for the lexicographically minimal term

in *Jn*(*φ* *∗* *r*(n)

*G*) (as well as the overall *≺*-minimal term in *φ*
*∗* *r*(n)

*G*). However, since
we only assume in this theorem the *meromorphy* (as opposed to the holomorphy) of the pullbacks: *φ* *∗* *f* *i∈M*(D), the analytic germ *φ* *∗* *r*<u>(n</u>) *G ∈* CJzK only extends mero- morphically, rather than holomorphically through D. But if we choose *h ∈O*(D) a holomorphic function such that *h*(0) = 1 and all *h · φ* *∗* *f* *i∈O*(D) are holomorphic, *∗ d d* then *h*(*z₁*)*··· h*(*zd*) *· φ* *r*(n) *G*(z) *∈O* D is holomorphic throughout D, and

has the same leading order jet *Jnφ* *∗* *r*(n) *G* as *φ* *∗* *r*(n)

*G*.
This puts us in a position to use [CDT21, Lemma 2.4.1] for upper-bounding the requisite coefficient *|c*n*|* in terms of the Mahler measure of the (homogeneous) poly- nomial *Jnφ* *∗* *r*(n) *G* = *Jnh*(*z₁*)*··· h*(*zd*) *· φ* *∗* *r*(n) *G*, in which certainly the overall lexicographically lowest term is the monomial *c*nz n in the multidegree n:

X*d* Z log *|c*n*|≤−n*log *|φ* *′*

(0)*|− nj*log*r*(*nj*)+ log *Jnh*(*z₁*)*··· h*(*zd*) *· φ*
*∗* *r*(n)*G µ*Haar*.* *j*=1 T *d*

(8.2.13) We can connect this to Bost’s blowing up argument in [Bos01, Equation (4.28) in Lemma 4.13] which shows

Z Z log *Jnh*(*z₁*)*··· h*(*zd*) *· φ* *∗* *r*(n)*G µ*Haar*≤* log *h*(*z₁*)*··· h*(*zd*) *· φ* *∗* *r*(n)*G µ*Haar T*d* ZT *d*

= log *φ* *∗* *r*(n)*G µ*Haar+ *Oh*(1)*.* T*d*

*∗* P *′* (8.2.14) k To recall Bost’s argument, write *h*(*z₁*)*··· h*(*zd*) *· G*(*φ* *r*(n)

(z)) =:k*∈*N*d c*kz, and
define

X *Ut*(z) := *c* *′* k*t* *|*k*|−n* z k *,* for *t ∈* C with *|t|≤* 1*.* (8.2.15) k*∈*N*d*

Then, by the z *7→ t*z substitution,

Z Z log *|Ut*(z)*| µ*Haar(z) = log *h*(*z₁*)*··· h*(*zd*) *· φ* *∗* *r*(n)*G µ*Haar(z) *− n*log *|t|.* T*d|t|*T*d* R (8.2.16) In particular, T*d* log *|Ut*(z)*| µ*Haar(z), which by (8.2.15) is clearly a subharmonic function in the single complex variable *t*, only depends on that complex variable *t* through *|t|* by means of the right-hand side of the identity (8.2.16). Hence the value R *∗* of that function at *t* = 1, which equals T*d* log *h*(*z₁*)*··· h*(*zd*) *· φ* *r*(n) *G µ*Haarbut is R also the *t ∈* T integral of T*d* log *|Ut*(z)*| µ*Haar(z), is no less than its value at *t* = 0, which is the left-hand side of the requisite bound (8.2.14). Next we follow the proof idea of [Bos20, Theorem 10.5.3], along with the discus- sion in [BC22, §§4.2–4.3] in order to pass from smooth Green functions to *C* b∆ ones. By the product structure of *L* and the computation from the proof of Lemma7.4.1,

we have Z X*d* Z log *∥φ* *∗* *r*(n)x *−D* *∥* (*φ∗L*) *µ*Haar= log *∥φ* *∗* *r*(*nj*)(*x* *−* *j D*)*∥O*(*D*)*µ*Haar T*d* *r*(n) *j*=1 T X*d* Z = *−* log + *|z|* *−*1 *c₁ φ* *∗* *r*(*nj*)*O*(*D*) + *∥φ* *∗* *r*(*nj*)(*x* *−D* )*∥* *φ∗O*(*D*) *|* *z*=0*.* D*r*(*nj*) *j*=1 (8.2.17) Since *x* *−D* *|* *x*=0is a Z-generator of the free Z-module *O*(*D*)0, we have

*∥φ* *∗* *r*(*nj*)(*x* *−D* )*∥* *O*(*D*) *|* *z*=0= *−*deg d *O*(*D*) 0= *−D* deg d *O*(1) 0 *.*

Putting together (8.2.13), (8.2.14), and (8.2.17), we have Z log *|c*n*|−* log *∥φ* *∗* *r*(n)*s∥*(*φ∗L*)*µ*Haar T*d* *r*(n)

X*d* *≤−n*log *|φ* *′*

(0)*|− nj*log*r*(*nj*) *j*=1
Z + log *|φ* *∗* *r*(n)*G*(z)*|−* log *∥φ* *∗* *r*(n)*s∥φ∗Lµ*Haar+ *Oh*(1) T*d* *r*(n)

X*d* Z = *−n*log *|φ* *′*

(0)*|− nj*log*r*(*nj*) *−* log *∥φ*
*∗* *r*(n)x *−D* *∥* (*φ∗L*) *µ*Haar+ *Oh*(1) T*d* *r*(n) *j*=1 X*d* = *−n*log *|φ* *′*

(0)*|− nj*log*r*(*nj*) *j*=1   X*d*
Z + *D*  deg ( d *O*(1)0) + log + *|z|* *−*1 *c₁*(*φ* *∗* *r*(*nj*)*O*(1)) + *Oh*(1) *j*=1 D

X*d*X*d* = *−n*log *|φ* *′*

(0)*|− nj*log*r*(*nj*) + *D T*b(*r*(*nj*)*,φ*) + *Oh*(1)*,* *j*=1 *j*=1
(8.2.18) where *T*b(*r*(*nj*)*,φ*)) is the Bost–Charles characteristic we defined in7.1.2, and the final equality derives from the projection formula [BC22, Proposition 7.2.2] applied to the morphism (*ι,φr*(*nj*)) in Remark7.3.2and Lemma7.4.5. We spell out that last step in more detail. Following the definitions of pullback of Hermitian vec- tor bundles in[BC22, §7.1.1.1] and the arithmetic intersection number in [BC22, Equation 6.2.4], we have Z (*ι,φr*(*nj*)) *∗* *O*(1) *·* ([0]*,*log + *|z|* *−*1 ) = deg d *O*(1)0+ log + *|z|* *−*1 *c₁*(*φ* *∗* (*O*(1)))*.* D

By the projection formula [BC22, Proposition 7.2.2] together with Lemma7.4.5, we derive the requisite equality

(*ι,φr*(*nj*)) *∗* *O*(1) *·* ([0]*,*log + *|z|* *−*1 ) = *T*b(*r*(*nj*)*,φ*))*,*

and the final line on (8.2.18) follows.

(n) (n + )
We claim that (8.2.18) implies for an arbitrary (*Q*i)i*∈V* *m* *d*

(*ϵ*)*∈ ED* ∖ *ED* a
uniform upper bound:

X*d*X*d* log *|c*n*|−∥*(*Q*i)i*∈V* *m* *d*

(*ϵ*)*∥≤−n*log *|φ*
*′*

(0)*|− nj*log*r*(*nj*)+*D T*b(*r*(*nj*)*,φ*))+*o*(*D*)*.* *j*=1 *j*=1
(8.2.19) *d* + *−*1 As *µ*Haaris not a continuous measure on D, we begin by approximating log <u>|</u>*z|* by a sequence (*gk*)*k∈*Nof smooth rotationally symmetric Green functions on D for the divisor [0]. Precisely, by [Bos20, page 268], we choose *gk∈ C* *∞*

(D) with
supp(*gk*) *⊂* D, such that *gk*(*z*) = *gk*(*|z|*) and *gk−* log + *|z|* *−*1 *→* 0 uniformly on D. Following the same argument as in the proof of Lemma7.4.1(see, for instance, [Bos20, pages. 270–271] for the one-dimensional case), we write *π* <u>i</u> *∂∂gk*= *−δ₀*+ *µk*, where *µk*is a smooth probability measure on D, and then, denoting by *µ* *d* *k*the *d* product measure induced from *µk*on D :

Z X*d* Z log *∥φ* *∗* *r*(n)x *−D* *∥* *φ∗L*) *µ* *d* *k*= *−D gkc₁*(*φ* *∗* *r*(*nj*)*O*(1)) + deg d *O*(1) 0 D *d* (*r*(n) *j*=1 D X*d* = *−D* (*ι,φr*(*nj*)) *∗* *O*(1) *·* ([0]*,gk*)*.* *j*=1

Moreover, since *gk*and *µk*are rotationally invariant, Poisson–Jensen gives:

X*d* Z log *|c*n*|* + *n*log *|φ* *′*

(0)*|* + *nj*log*r*(*nj*) *≤* log *|Jn*(*φ*
*∗* *r*(n)*G*)(z)*|−* log*|*z*|* n *µ* *d* *k* D *d* *j*=1 Z Z = log *|Jn*(*φ* *∗* *r*(n)*G*)*| µ* *d* *k− n* log *|z|µk*; D *d* D

## and our previous argument gives

Z Z log *|Jn*(*φ* *∗* *r*(n)*G*)*| µ* *d* *k≤* log *|φ* *∗* *r*(n)*G| µ* *d* *k* *.* D *d* D *d*

*d d* Since *µk*is smooth on D and D is compact, there exists a constant *Ck>* 0 depending only on *d,gk,φ,* r (but independent of *n,D*, and *s*), such that *Ckφ* *∗* *r*(n) *ν* = V*d* *∗ ∗ d d* *Ck j*=1pr*jφ* *r*(*nj*) *ω*FS*≥ µk*as a pointwise inequality for smooth (*d,d*)-forms on D.

Therefore, we have

log*∥*(*Q*i)i*∈V* *m* *d*

(*ϵ*)*∥*
Z <u>12</u> *≥* max log *∥Q*i*∥* = max log *∥Q*i*∥* *L* *ν* i*∈Vmd*(*ϵ*) 2*md*

|i∈V|(ϵ)|X (C)|
|---|---|---|
|i∈V (ϵ)|D|∗ r(n) i|
|d||d 1≤i≤m,|
||D|z∈D ∗ r(n) 2 (φ|
|D|∗ r(n)|(φ|

Z 1 12 *d* *≥−* log*Ck*+ max log *∥φ Q ∥* (*φ∗L*) *µk* 2 2*md d r*(n)     Z 1*d*1*∗* 2 *d* *≥−* log*Ck−* log *m* (*D* + 1) max *|fi*(*z*)*|* + log *∥φr*(n)*s∥* (*φ∗L*) *µk* 2   2D*d r*(n) Z *′*<u>1</u>*d* *> −Ck− d*log*D* + log *∥φ s∥∗*

*L*) *µk*
2 *d r*(n) Z *≥−Ck* *′* *− d*log*D* + log *∥φ s∥ ∗*

*L*) *µ* *d* *k* *,*
*d r*(n)

where *Ck* *′* *>* 0 is a constant only depending on *d,m, {fi},gk,φ,* r (but independent of *n,D*, and *s*), and the last inequality follows from the quadratic mean — geometric *d d* mean inequality since *µk*is a probability measure on D (see for instance [BGS94, (1.4.10)]). We get:

X*d* Z log *|c*n*|−* log*∥*(*Q*i)i*∈V* *m* *d*

(*ϵ*)*∥≤ − n*log *|φ*
*′*

(0)*|− nj*log*r*(*nj*) *− n* log *|z| µk* *j*=1 D
X*d* + *D* (*ι,φr*(*nj*)) *∗* *O*(1) *·* ([0]*,gk*) + *o*(*D*)*,* *j*=1 (8.2.20) giving for any fixed *γ ≥* 0 independent of *k* and *D*, and for all large enough *k ≫* 1:

(n)P*d d*
*′* <u>h∞(ψ</u>

<u>D) +j=1njlogr(nj)</u>
X *∗* lim sup *≤* (*ι,φr*(*nj*)) *O*(1) *·* ([0]*,gk*) *D→∞D* *j*=1 *|*n*|≥γD*(8.2.21) Z *− γ* log *|φ* *′*

(0)*|* + log *|z| µk,* D
where the dash over the limit supremum indicates that we consider all n *∈ VD* *d*

with *|*n*|≥ γD* and sharing some fixed *r*(n) (note that there are only (*l*+ 1) *d* many possibilities of *r*(n)). Here, remarking that log *|φ* *′*

(0)*| >* 0 while the uniform limit
*g* *k→* log + *|z|* *−*1 on D implies

Z log *|z| µk→* 0*,* D

the meaning of “large enough R *k*” is specified by the positivity of the term log *|φ* *′*

(0)*|*+
log *|z| µ*. At this point, the requisite estimate (8.2.19) follows³⁴ form the con- D *k* vergence

lim (*ι,φr*(n)) *∗* *O*(1) *·* ([0]*,gk*) = *O*(1) *·* (*ι,φr*(n))*∗*([0]*,*log + *|z|* *−*1 ) *k→∞* X*d* = *T*b(*r*(*nj*)*,φ*)*.* *j*=1

Armed with (8.2.19), and using inputs from the functional bad approximability theorems in § 3.2(which are in place since, in all cases, the *fi*are holonomic functions; noting that the proof of Lemma P

7.3.17entails automatic holonomicity
*′ r* from the condition log *|φ* (0)*| >h*=1max₁*≤i≤mbi,h*), we now estimate the total contribution X+

(n) X
(n)
rank *E*

(n) */E*
(n) *· h∞*(*ψD*) = *h∞*(*ψD*)
n*∈*N*d*n*∈VDd*

of the archimedean height showing in the right-hand side of Bost’s slopes inequality (7.2.14). For any *ϵ* *′* *>* 0, Lemma3.2.14shows that all *D ≫ϵ′,{fi}*1 satisfy

*d ′ d* *VD ⊂* [0*,* (*m* + *ϵ*)*D*]*.*

(In the Lemma, we may pick *ε* := *ϵ* *′* */*2 and we consider *D ≫ϵ′,{fi}*1 such that *ϵ* *′* *D/*2 *> C*(*ε*).) By (8.2.19), which by definition is an upper bound on the n th

archimedean evaluation height *h∞*(*ψD* n ), we have: X

(n)
*h∞*(*ψD*) n*∈VDd*   X X X*d*<u>n</u> <u>j</u> *≤−* log *|φ* *′*

(0)*|*  *|*n*|* + *D −* log*r*(*nj*) + *T*b(*r*(*nj*)*,φ*)) + *o*(*D*
*d*+1 )*.* *d dj*=1 *D* n*∈VD* n*∈VD* (8.2.22)

34To be fully rigorous, the proof of (8.2.19) is completed by the paragraph below. We firstly note a mild sloppiness in our formulation due to the involvement of *γ* and the requirement to only work with the n constrained by *|*n*|/D ≥ γ*. In practical terms, we use a large deviations bound to show that *|*n*|/D* = *d*(*m/*2 + *o*(1)) for most n *∈VDd*, and take *γ* = *d*(*m/*2 *− ϵ*0) with *ϵ*0*→* 0 in

|to show that |n|/D = d(m/2 + o(1)) for most n ∈VD||||, and take γ = d(m/2 − ϵ||) with ϵ|→ 0 in|
|---|---|---|---|---|---|---|---|
|the end. Then (8.2.21) is used for these n, while a trivial estimate applies to the leftover meagre||||||||
|set of n.||||||||
|In any|case, here|is a rigorous|completion|of the proof|of the requisite|R bound|(8.2.19).|
|For any|ϵ > 0, we|can pick k|≫ 1 (depending|on d)|such that|log |z| µ|< ϵ, and|
|(ι,φ such that the o(D) in (8.2.20) is < ϵD/2. From (8.2.21), At this point (8.2.19) follows by Lemma7.3.17and Shidlovsky’s lemma, which give n = |n| =|) O(1) · ([0],g h (ψ) ≤−n log |φ|) − P (0)|− X n|Tb(r(n),φ)) log r(n ) + D X Tb(r(n ),φ)) + ϵ(n + D).|< ϵ. For this specific k, we consider D ≫ 1||||
|O(dD) for n ∈VD|.|||||||

D *k* *∗ d* *r*(n) *k j*=1 *j*

(n) *′*
*d d* *∞ D j j j* *j*=1 *j*=1

*d*

## We estimate the quantities

X X X*d*X X*d* *|*n*|,* (*nj/D*) log*r*(*nj*)*, T*b(*r*(*nj*)*,φ*)) n*∈VDd*n*∈VDdj*=1 n*∈VDdj*=1

using the following consequence of Theorem4.2.1, to the effect that most n *∈VD* *d*

have uniformly distributed components. Similarly to § 6.2, recall from the statement of Theorem8.0.1, we use *Pεd*(*N*) *⊂* [0*,N*] *d* *∩* Z *d* to denote the subset of those n for which the normalized ([0*,*1)*,µ*Lebesgue) discrepancy of *{ni/N}* *d* *i*=1is *≤ ε*, and *Bd* *ε*

(*N*) to denote the complement of *Pεd*(*N*) in [0*,N*]
*d* *∩* Z *d*.

Lemma 8.2.23. *There is a function c* : (0*,*1) *→* (0*,*1)*, such that the following* *holds.* *Consider an ϵ* *′′* *∈* (0*,*1)*. Then, for all ϵ* *′* *>* 0 *small enough with respect to ϵ* *′′* *,* n *′′* o # *VD* *d* *∩ Bd* *ϵ* ((*m* + *ϵ* *′* )*D*) *′′* lim *d* = *O e* *−c*(*ϵ*)*d* *,* *D→∞* #*VD*

*where the implicit coefficient is absolute.* n *′′* o *′′* *Proof.* Note that # *VD* *d* *∩ Bd* *ϵ* ((*m* + *ϵ* *′* )*D*) *≤* #*Bd* *ϵ* ((*m* + *ϵ* *′* )*D*), and recall that

<u>#VD</u> *d* <u>rank ED</u> lim lim *d d* = *d d* = 1*.* *d→∞ D→∞ m D m D* *ϵ* *′′ ′* <u>#Bd((m+ϵ)D)</u>*−cd* Hence, it suffices to show that lim*D→∞* *mdDd* = *O*(*e*) for some *c* = *c*(*ϵ* *′′*

) *>* 0 and a small enough *ϵ*
*′*. By Theorem4.2.1, we have *ϵ* *′′* *′ ′ d −c₀*(*ϵ* *′′* )*d* lim #*Bd*((*m* + *ϵ*)*D*) */*((*m* + *ϵ*)*D*) = *O*(*e*))*,* *D→∞* with a certain *c₀*(*ϵ* *′′*

) *>* 0 and an absolute implicit coefficient. For *ϵ*
*′* sufficiently *′′ ′ d d c₀*(*ε* *′′*

)*d/*2
small in terms of *c₀*(*ϵ*), we will have lim*D→∞*((*m* + *ϵ*)*D*) */*(*mD*) = *O*(*e*). We obtain the desired bound with *c* := *c₀/*2. □

Now, for an arbitrary *ϵ* *′′* *>* 0, we pick the sufficiently small *ϵ* *′* *>* 0 as guaranteed by Lemma8.2.23, and apply Lemma3.2.14as discussed above to obtain that *VD* *d* *⊂* *′ d* [0*,* (*m* + *ϵ*)*D*] for *D ≫* 1. We obtain: ( P) P

||n∈V|n∈V ∩P|((m+ϵ)D)|
|---|---|---|---|
|d→∞ D→∞|d d+1||d|
|d→∞ D→∞|D|d|′′|

<u>D</u> *d* <u>|n|</u> <u>D</u> *d* <u>d</u> *ϵ′′ ′*<u>|n|</u> lim lim *≥* lim lim *dm D d→∞ D→∞ dD*#*VD*

*d ϵ* *′′* *′ ′* *√* <u>(#V ∩ Pd((m + ϵ)D))(m + ϵ)(1 − 2 ϵ)/2</u> *≥* lim lim #*VD* *′* *√* = (*m* + *ϵ*)(1 *−* 2 *ϵ′′*)*/*2*.*

Here, the second inequality follows upon remarking that the definition of the dis- *√* *′ ′′* *′′* *′* crepancy function implies *|*n*|≥ dD*(*m*+*ϵ*)(1*−*2 *ϵ*)*/*2 for all n *∈ Pdϵ*((*m* + *ϵ*)*D*); and the last equality follows from Lemma8.2.23which implies that, for fixed *ϵ* *′′* *,ϵ* *′*, *d ϵ* *′′* *′* n o <u>#VD∩ Pd((m + ϵ)D)</u>*−c*(*ϵ′′*)*d* lim lim *d* = lim 1 *− O*(*e*) = 1*.* *d→∞ D→∞* #*VD d→∞*

Now we let *ϵ* *′′* *→* 0 (this will force *ϵ* *′* *→* 0). We get: ( P) <u>n∈VD</u>*d* <u>|n| m</u> lim lim *d d*+1 *≥.* (8.2.24) *d→∞ D→∞ dm D* 2

Similarly, still directly from the definition of the discrepancy function, we have the *d* *′′* *′* following evaluation for all n *∈VD ∩ Pdϵ*((*m* + *ϵ*)*D*):

X*d*n o *−*(*nj/D*) log*r*(*nj*) + *T*b (*r*(*nj*)*,φ*)) *j*=1 X*l√* <u>d</u> b ( <u>1</u>2+1 2 *′* *′′* = (*αk*+1*− αk*)*T rk,φ*) *−* (*αk− αk*) log*rk*+ *O d*(*ϵ* + *ϵ*)*,* *m* 2 *k*=0 (8.2.25) recalling the notations (7.1.7) and (8.2.12). (The implicit coefficient here depends linearly on *m|* log *r₀|* + *T*b(1*,φ*).) A partial summation now gives  P P   <u>n∈V</u>*d*<u>∩P</u>*ϵ′′*<u>((m+ϵ</u>*′*<u>)D)</u> *d* <u>j=1</u>*−*(*nj/D*) log*r*(*nj*) + *T* b(*r*(*n* *j* )*,φ*))  lim lim <u>D d</u> *d d* *d→∞ D→∞*  *dm D* 

X*l*<u>b( b(</u>2*√* b(1 <u>1 (T rk,φ) − T rk−1,φ))</u>*′* *′′* = *T,φ*) *−* + *O*((*ϵ* + *ϵ*))*,* 2*m* log*rk−* log*rk−*1 *k*=1 (8.2.26) and the last error term goes to 0 once we take *ϵ* *′′* *→* 0 (which implies *ϵ* *′* *→* 0). Further, for all n *∈VD* *d*, we certainly have the following trivial bound

X*d* *−*(*nj/D*) log*r*(*nj*) + *T*b (*r*(*nj*)*,φ*)) *≤ d*(*m* + *ϵ* *′* )*|*log *r₀|* + *dT*b(1*,φ*)*,* *j*=1

and thus P P*d* b <u>n∈VD</u>*d*<u>∩Bd</u>*ϵ′′*<u>((m+ϵ</u>*′*<u>)D) j=1</u> *−*(*nj/D*) log*r*(*nj*) + *T* (*r*(*nj*)*,φ*)) lim lim *d d* = 0*.* *d→∞ D→∞ dm D* (8.2.27) Combining (8.2.22), (8.2.24), (8.2.26), and (8.2.27), we arrive at our total archimedean evaluation height bound:  P  *d* <u>h</u> *∞*<u>(ψ</u>

(n) <u>)</u> 
<u>n∈VDD</u> lim lim *d d*+1 *d→∞ D→∞*  *dm D*  (8.2.28) X (*l*b( b(2 *m′* b(1 1 *T rk,φ*) *− T rk−*1*,φ*)) *≤−* log *|φ* (0)*|* + *T,φ*) *−.* 2 2*m* log*rk−* log*rk−*1 *k*=1

8.2.29. *Non-archimedean estimate.* The main idea here is similar to § 6.6.
(n)P(n) *d*
Let *h*fin(*ψD*) denote*v*∤*∞hv*(*ψD*). For n *∈VD* and a prime *p*, by definition,

(n)
*hp*(*ψD*) is log*p* times the maximal P *p*-adic valuation *vp,*nof the denominators of the (n *− D*)-th coefficient ofi*∈V* *m* *d*

(*ϵ*)*f*i*Q*iacross all (*Q*i)i*∈Vmd*(*ϵ*)*∈ ED*. Since all
*Q*i(x) are Z-linear combinations of monomials x k with k *∈* [*−D,*0] *d*, it follows that *v* *p,*nis at most the maximum of the *p*-adic valuations of the denominators of the

x m coefficients of all *f*i(x) for all m with (*nj− D*) + *≤ mj≤ nj*for all 1 *≤ j ≤ d*; here for once we write ( Q *nj− D*) + := max(*nj− D,*0). We consider separately the *r ei* *h*=1[1*,...,bi,hn*] and the *n* pieces of the *p*-denominators of the coefficients of *f* *i*

(*x*):
  X*d*  *v* *p,* *♭*
n:= max val*p*([1*,...,bij,*1*· mj*]*···* [1*,...,bij,r· mj*])*,*
m*⪯*n*,* i*∈Vmd*(*ϵ*)  *j*=1 

  X*d*  *v* *p,* *♯* n:= max *eij*val*p*(max*{mj,*1*}*)*,* i*∈Vm* *d*

(*ϵ*)
*j*=1  (*nj−D*) + *≤mj≤nj,∀*1*≤j≤d* where val*p*denotes the usual *p*-adic valuation with val*p*(*p*) = 1. Here we use the convention that for *mj*= 0, we set [1*,...,bij,h· mj*] = 1. By definition, we have

*v* *p,*n*≤ vp,* *♭* n+ *vp,* *♯*

n*.* (8.2.30)
We continue with the notations from § 8.2.11; in particular, *VD* *d* *⊂* [0*,* (*m* + *ϵ* *′* )*D*] *d* *♭ d ϵ* *′′* *′* by Lemma3.2.14. We firstly discuss *vp,*n. For the case n *∈VD ∩ Bd*((*m* + *ϵ*)*D*), Q*r* we stick to the trivial bound. Observe that*h*=1[1*,...,* (max₁*≤i≤mbi,h*) *· n*] is a multiple of the denominators of the *x* *n* -coefficients of all *f₁,...,fm*. By the prime number theorem, it follows that *r* ! X X *v* *p,* *♭* nlog *p ≤* max *bi,h|*n*|* + *o*(*|*n*|*)*.* (8.2.31) 1*≤i≤m* *p h*=1 *d ϵ* *′′* *′ ′* Summing over all n *∈VD ∩ Bd*((*m* + *ϵ*)*D*), so that in particular *|*n*|≤ d*(*m* + *ϵ*)*D*, we have, as *d →∞*: ( P P *♭* )

||n∈V ∩B|((m+ϵ)D)|p,n|
|---|---|---|---|
|D→∞ D→∞|r h=1|d d+1 ≤i≤m|′|
||r h=1 1≤i≤m|i,h|)d|
||d|||

*D* *d* *d* *ϵ′′ ′pv* log*p* lim sup *dm D* ( P *′′* ) *d ϵ ′* <u>( max₁ bi,h) (m + ϵ)Dd #VD∩ Bd((m + ϵ)D)</u> *≤* lim sup *d d* *dD m D*

X*′′* !!

= *O* max *b* (*m* + *ϵ* *′* )*e* *−c*(*ε* = *od→∞*(1)*.*

(8.2.32) *′′* *′* For the case n *∈VD ∩ Pdϵ*((*m* + *ϵ*)*D*): at a fixed *p*, our assumption on the de- nominator types of the *fi*says that the *p*-adic valuation of the denominators of the coefficients of all the monomials with exponent vectors *⪯* n in *f*iis at most

X*d*
val*p*[1*,...,bij,*1*· nj*]*···* [1*,...,bij,r· nj*];
*j*=1 p for *p >* (max*i,hbi,h*)(*m* + *ϵ′*)*D*, this equals #*{*(*j,h*) : *p ≤ bij,hnj}*. Therefore, by the prime number theorem and the definition of *τ* *♭♭*

(b), we have
( P P *♭* ) n*∈VDd∩Pdϵ′′*((*m*+*ϵ′*)*D*) *p* *v* *p,*nlog*p* <u>1</u>*′ ♭♭* lim lim *d d*+1 *≤* (*m* + *ϵ*)*τ* (b) + *oϵ′′→*0(1)*.* *d→∞ D→∞ dm D* 2 (8.2.33)

Combining (8.2.32) and (8.2.33), we get (noting that *ϵ* *′′* *→* 0 has, by implication, *ϵ* *′* *→* 0): ( P P *♭* ) <u>n∈VD</u>*d*<u>pvp,nlogp 1</u>*♭♭* lim lim *d d*+1 *≤ mτ* (b)*.* (8.2.34) *d→∞ D→∞ dm D* 2

Finally, we turn to *vp,* *♯*

n. For any n *∈ VD*
*d* *⊂* [0*,* (*m* + *ϵ* *′* )*D*] *d*, at a given *p*, we defined *vp,* *♯* nas the maximal valuation of the denominators of the coefficients of all Q*d m* *jeij d* monomials*j*=1*xj/mj*ranging over all i *∈ Vm*(*ϵ*) and all exponent vectors m such that (*nj− D*) + *≤ mj≤ nj*for all 1 *≤ j ≤ d*. It satisfies   X*d*  *v* *p,* *♯* n*≤* max *eij*val*p*([max*{nj− D,*1*},...,nj*]) i*∈Vmd*(*ϵ*)  *j*=1  (8.2.35) X*d* *≤* max *ei*val*p*([max*{nj− D,*1*},...,nj*])*.* 1*≤i≤m* *j*=1

It is here that we use the cutoff parameter *ξ* of the defining formula (6.0.5). Sum- ming over all *p ≥ ξD*, we derive the estimate

X X*d*X *v* *p,* *♯* nlog *p ≤* max *ei*val*p*([max*{nj− D,*1*},...,nj*]) log *p.* 1*≤i≤m* *p≥ξD j*=1 *p≥ξD* (8.2.36) *′′* *′* Since the n *∈ Pdϵ*((*m* + *ϵ*)*D*) have uniformly distributed components up to nor- malized discrepancy *≤ ϵ* *′′*, Lemma5.0.4with the prime number theorem yields   X  X  *v* *p,* *♯* nlog*p* *d ϵ′′*   n*∈VD∩Pd*((*m*+*ϵ′*)*D*) *p≥ξD*(8.2.37)

*′ d−*1 *d*+1 +*ϵ* *′√* *′′ d*+1 *≤ d* max *ei*(*m* + *ϵ*) *D I* *ξm*

(*ξ*) 1 + *O*( *ϵ*) + *o*(*D*)*.*
1*≤i≤m*

The complementary meagre set of n is once again handled by the trivial estimate: ( P) X <u>p≥ξDvp,</u> *♯* <u>nlogp</u>*′′* *d d*+1 = *O* max *ei*(*m* + *ϵ* *′* )*e* *−c*(*ϵ*)*d*

*d ϵ′′ ′* *dm D* 1*≤i≤m* n*∈VD∩Bd*((*m*+*ϵ*)*D*) = *od→∞*(1)*.* (8.2.38) Therefore, taking *d →∞* and noting again that *ϵ* *′′* *→* 0 entails *ϵ* *′* *→* 0, we arrive at the limit majorization ( P P *♯* ) *d* <u>vp,nlogp (max e) I</u> *m*

<u>(ξ)</u>
<u>n∈VDp≥ξD 1≤i≤m i ξ</u> lim lim *d d*+1 *≤.* (8.2.39) *d→∞ D→∞ dm D m*

It remains to estimate the *p ≤ ξD* contribution. Here we use the fact that the multi-index i *∈ Vm* *d*

(*ϵ*) is *ϵ*-balanced. Therefore, once again by the prime number
theorem (indicating that we only count val*p*= 1), we have asymptotically as *D →*

*∞*:   X X  X*d*  *v* *p,* *♯* nlog *p ≤* max *eij*val*p*([1*,...,nj*]) log*p* i*∈Vmd*(*ϵ*)  *p≤ξD p≤ξD j*=1   X  X*d*  *≤* max *eij*log*p* + *o*(*D*) i*∈Vmd*(*ϵ*)  *p≤ξD j*=1 P*m* <u>i=1ei</u> = *dξD* + *O*(*ϵ*) + *o*(*D*)*.* *m*

Therefore, once we let *D →∞* followed by *d →∞* and then *ϵ* *′′* *→* 0 (entailing *ϵ* *′* *→* 0), we derive P *♯*P*m* *d* <u>vp,nlogp ξ( e) + O(ϵ) + (max e)I</u> *m*

<u>(ξ)</u>
<u>n∈VDi=1 i 1≤i≤m i ξ</u> lim lim *d d*+1 *≤.* *d→∞ D→∞ dm D m* (8.2.40)

*Conclusion of the proof of Theorem8.0.1.* We derive the desired bound from Bost’s slopes inequality (7.2.14), upon collecting Lemma8.2.5and the estimates (8.2.28), (8.2.34), and (8.2.40), and finally by letting *ϵ →* 0 in the end. The proof of (8.0.5) differs only in the archimedean evaluation height estimate, *′*Q*l ⊗sh* upon replacing *L* by *L* =*h*=0*Lr* *h* and inputting the bound from § 7.6. □

Remark 8.2.41. In the case (such as we have in all our applications in this paper) that the *m*-dimensional Q(*x*)-vector space SpanQ(*x*)*{f₁,...,fm}* is closed under dif- ferentiation, we can apply the more elementary Shidlovsky lemma (Theorem3.2.8, which is much easier to prove and effectivize than Theorem3.2.13); in this situa- tion, the statement of Lemma3.2.14applies even with *ϵ* = 0. In this situation, the large deviations bound quoted from Theorem4.2.1in the proof can be replaced by the most rudimentary weak law of large numbers. *△*

Remark 8.2.42. The proof immediately gives the following formal generalization to a number field *K*. For each *σ* : *K ,→* C, we consider a holomorphic mapping *φσ*: (D*,*0) *→* (C*,*0) with *φ* *′σ*

(0) *̸*= 0. Assume there exists an *m*-tuple *f₁,...,fm∈*
*K*J*x*K of *K*(*x*)-linearly independent formal functions with denominator types of the form X *∞* <u>x</u> *n* *f* *i*

(*x*) = *ai,*0+ *ai,n*
*e* *i* *, ai,n∈OK,* *n*=1
*n* [1*,...,bi,*1*· n*]*···* [1*,...,bi,r· n*]

where *ei,bi,j*are the same as in Theorem6.0.2, and such that for all *i ∈{*1*,...,m}* and *σ* : *K ,→* C,we have *fi*(*φσ*(*z*)) *∈* CJ*z*K convergent on *|z| <* 1. If

<u>1</u> X*′* log *|φσ*(0)*| > σm,* [*K* : Q] *σ*: *K,→*C

then all *fi*are holonomic functions, and P RR <u>σ: K,→C T2log |φσ(z) − φσ(w)| µHaar(z)µHaar(w)</u> *m ≤* P *′ ♭♭ ♯* *.* (*σ*: *K,→*Clog *|φσ*(0)*|*) *−* [*K* : Q](*τ* (b) + *τ* (e))

The convexity improvements also extend in the obvious way. *△*

8.3. The slopes method in Theorem6.0.2. We showed in § 8.1that Theo- rem7.0.1formally implies the corresponding particular case Corollary6.0.14of Theorem6.0.2. In this brief section, we comment how Theorem6.0.2can be more directly recovered in the framework of the preceding proof. In constructing the Euclidean lattice *ED*, in addition to only considering the split-variable products *f*iwith i *∈ Vm*
*d*

(*ϵ*), we may also — as in the Thue–Siegel
lemma construction in § 6.2— constrict the monomials x k to have exponent vec- tors k with uniformly distributed components *{ki}*. More precisely, define the free Z-module: M *ED* := *f*iZx k *,* i*∈Vmd*(*ϵ*)*,* k*/D∈Pϵd*

where *Pϵd*was defined in (6.2.1). Then indeed we have the requisite double limit

<u>rkED</u> lim lim *d d* = 1*.* *d→∞ D→∞ m D*

We equip *ED* with the Euclidean metric that makes *{f*ix k *}* i*∈Vmd*(*ϵ*)*,*k*/D∈Pϵd*an or- thonormal basis. In Theorem6.0.2, we are given a set of *l* + 1 holomorphic mappings (6.0.7), and corresponding division point parameters 0 = *γ₀ < γ₁ < ... < γl< γl*+1:= *m*. Like in § 6.4, the meaning of these numbers is that we will use the Poisson–Jensen formula for *φk j j k k*+1

|(z ) for the unique k = k(j) determined by n|/D ∈ [γ|,γ ); we use|
|---|---|---|
|j ′|d||
|(n) (n)|d|′ d|

*φl*(*zj*) for *n /D ∈* [*m,m* + *ϵ*). We continue to use *VD* to denote the set of n such + that rank *ED /ED* = 1; recall that for *D ≫* 1, we have *VD ⊂* [0*,* (*m* + *ϵ*)*D*]. For all n *∈VD* *d*, the ensuing evaluation height estimate is   Z  X*d* 

(n)
*h∞*(*ψD*) *≤ D* max *tj*log *|φk*(*j*)(*zj*)*| µ*Haar T*d* t*∈Pϵd**j*=1

X*d* *−|*n*|*log *|φ* *′l*

(0)*|− nj*log *|φ*
*′k*

(*j*)(0)*/φ* *′l*
(0)*|* + *o*(*D*)*.*
*j*=1

As in any case we have the trivial bound   X*d*  max *tj*log *|φk*(*j*)(*zj*)*| ≤ d*max log *|φk|,* t*∈Pϵd* *j*=1  *k,*T

an argument similar to § 8.2.11shows  P   P  *d* <u>h</u> *∞*<u>(ψ</u>

(n) <u>)</u>  *d ϵ′′ ′*<u>h</u>*∞*<u>(ψD</u>
(n) <u>)</u> 
<u>n∈VDD n∈VD∩Pd((m+ϵ)D)</u> lim lim *d d*+1 *≤* lim lim *d d*+1

|d|d+1|d→∞ D→∞|||
|---|---|---|---|---|
||||d||
|d→∞|T n∈P ′l|t∈P, (m+ϵ )D l 2+1|j=1 j 2|k(j) j ′ k′|

*d→∞ D→∞*  *dm D*  *d→∞ D→∞*  *dm D*      Z      <u>1</u> X   *≤* lim max *t* log *|φ* (*z*)*| µ*Haar   *d d ϵd*    *ϵ′′ ′*  *d*()

*√* *m* 1 X *|φ* (0)*|′* *′′* *−* log *|φ* (0)*|−* (*γk− γk*) log + *O*(*ϵ* + *ϵ*) *|φ* *l*

(0)*|*
*k*=0

|THE LINEAR INDEPENDENCE OF 1,|ζ(2), AND L(2,χ|)|
|---|---|---|
|′|||

*−*3 145

*′′* *d* Given n *∈ Pdϵ*((*m* + *ϵ*)*D*), asymptotically as *d →∞*, almost all z *∈* T have the property that for every *k ∈{*0*,*1*,...,l}*, the set *{zj}k*(*j*)=*k*is equidistributed in the uniform measure *µ*Haarof T. Mirroring § 6.4, we thus define a function Φ*φ,γ* on T by the piecewise splicing rule³⁵

2*πit* 2*πiγk* <u>mt−γk</u> +1*−γk* Φ(*e*)*φ,γ*:= *φke,* for *t ∈* [*γk/m,γk*+1*/m*)*.*

In (6.0.8), we have *gφ,γ*(*t*) = log*|*Φ*φ,γ*(*e²* *πit* )*|*. Then, as in § 6.5.15, we have     Z  *d*     <u>1</u> X   lim *′* lim *′′* lim max *tj*log *|φk*(*j*)(*zj*)*| µ*Haar *ϵ→*0 *ϵ ,ϵ →*0 *d→∞* 

|T t∈P|,|k(j) j|
|---|---|---|
|n∈P|(m+ϵ )D|1 ∗,γ|
|||0 φ|

 *d d ϵd*    *ϵ′′ ′* *j*=1  *d*() Z = *t · g* (*t*)*dt.*

The argument for the non-archimedean estimate is the same as § 8.2.29, and we recover the thesis of Theorem6.0.2:

|n P|o|
|---|---|
|1 l|2 |φ (0)||
|m k=1|k |φ (0)||
|′ ♭♭|♯|

R₁ *∗* *′* <u>k</u> 0 2*t · gφ,γ*(*t*)*dt* + *γ* log*′* *k−*1 *m ≤.* (8.3.1) log *|φ* *l*

(0)*|−* (*τ* (b) + *τ* (e))
Let us for concreteness now specialize to the setup *φk*(*z*) := *φ*(*rkz*) of § 7.4; the argument there can equally be adapted to the general situation. If now we select our division parameters *γ* to be the slopes *γk*:= *βk*(*s* *∗*

*h*) in Theorem7.6.4(assume
the linear algebra condition of that theorem to be satisfied), then by § 8.1, we have Z1 X*l* *∗,γ*12<u>rk</u> 2*t · gφ*(*t*)*dt* + *γk*log 0*mk*=1*rk−*1 Z1 X*l* *∗* 2*πit*<u>1</u>2+1 2 = 2*t*(log*|*Φ*|*) (*e*)*dt −* (*γk− γk*) log*rk* 0*mk*=0 *l* *′ ′* 1 X2+1 2 *≥ L · L −* (*βk− βk*) log*rk* *m* *k*=0 *l* *′ ′* 1 X2 = *L · L* + *βk*(log*rk−* log*rk−*1) *m* *k*=1 *l* *′ ′* 1 X *′ ′* = *L · L* + *βk*(*Lrk· L − Lrk−*1*· L*) *m* *k*=1 X*l* *′ ′ ′* <u>1</u> *′* = *L · L* + *L · L₁ −* (*βk*+1*− βk*)*Lrk· L* *m* *k*=0 *′* = *L · L₁,*

which is the numerator of the bound that we obtained in § 8.2. In practice, § 8.1.16 suggests these two bounds to be pretty close. In particular, numerically speaking,

35Note that this function is different from the multivariable Φ in § 6.4.

we do not need *γk*or *βk*to be exact the heuristically optimal choice. The bound (8.3.1) holds for any choice of *γ* = *{γk}*.

9. The relationship between *Y* (2) and *Y₀*(2)
There is a natural identification of *Y* (2) with P¹∖ *{*0*,*1*, ∞}* given by the coordi- nate *λ* with equation (1.2.8). If we let *Y₀*(2) denote the modular curve of level Γ₀(2), then *Y₀*(2) is also rational with a hauptmodul Y *∞* <u>λ</u>*n* 24<u>∆(2τ)</u>2*πiτ* *h* := *λ* + = *−*256*q* (1 + *q*) = *−*256 *·, q* = *e,* (9.0.1) *λ −* 1 *n*=1 ∆(*τ*)

where this time we write *q* = *e²* *πiτ* in comparison to *q* = *e* *πiτ* in equation (1.2.8). Just as with *λ*, we also view *h* by abuse of notation as a function of the param- eter *q ∈* D. The parameter *h* gives an identification of *Y₀*(2) with P¹ ∖ *{*0*, ∞}*. The map *Y* (2) *→ Y₀*(2) of modular curves is smooth as a map of algebraic stacks, but not of the underlying coarse moduli spaces. To properly account for this, it is better to remember that *Y₀*(2) has an elliptic point of order 2 at *h* = 4, which is the branch point of the double covering *λ 7→ h* = *λ²/*(*λ −* 1), with *λ* = 2 for its unique preimage: the ramification divisor of the branched covering *Y* (2) *→ Y₀*(2) as algebraic curves. On the stacks level, *Y* (2) *→ Y₀*(2) is an ´etale map which is a Galois covering of degree 2, and so there is a natural relation between invariant functions on *Y* (2) and functions on *Y₀*(2). However, as we shall see below, this relationship also respects some arithmetic properties of the corresponding power series expansions. First we remark that the transformation <u>x</u> *w* : *x 7→ ∈* ZJ*x*K (9.0.2) *x −* 1 is an involution of P¹ ∖ *{*0*,*1*, ∞}* that preserves 0 and swaps 1 and *∞*. The in- tegrality properties of this map (and its inverse) means that if *f* (*x*) *∈* QJ*x*K has a certain denominator type then so does *f* (*w*(*x*)). Second, we note that the map *w* of equation (9.0.2) is precisely the non-trivial Galois automorphism of (the function field of) *Y* (2) over *Y₀*(2).

Lemma 9.0.3. *Let S ⊂* P¹ ∖ *{*0*,*1*, ∞} be a finite set invariant under the involu-* *tion w of equation* (9.0.2)*, and define T ⊂* P¹ ∖ *{*0*, ∞} to be the image of S under* *the map x 7→ y, where* <u>x x²</u> *y* := *x* + *w*(*x*) = *x* + =*.* (9.0.4) *x −* 1 *x −* 1 *Consider c₁,...,cr∈* [0*, ∞*)*, and let f*(*x*) *∈* QJ*x*K *be a power series of the form* X *∞* <u>x</u> *n* *f* (*x*) = *an*Q*r∈* QJ*x*K*, an∈* Z *∀n ∈* N*,* (9.0.5) *n*=0 *i*=1 [1*,...,cin*]

*which converges on a neighborhood of x* = 0 *and continues analytically as a holo-* *morphic function along all paths in* P¹ ∖ *{*0*,*1*,S, ∞}. Then:*

*(1)The function f* (*w*(*x*)) *∈* QJ*x*K *is also of the form (9.0.5).*
*(2)If f*(*x*) = *f* (*w*(*x*))*, then we may use* (9.0.4) *to formally write f*(*x*) *as a* *power series f*(*x*) = *F* (*y*) *∈* QJ*y*K *that satisfies* X
*∞* <u>y</u> *n* 2*F* (*y*) = *bn*Q*r∈* QJ*y*K*, bn∈* Z *∀n ∈* N*,* (9.0.6) *n*=0 *i*=1 [1*,...,*2*cin*]

*converges in a neighborhood of y* = 0*, continues analytically as a holo-* *morphic function along all paths in* P¹ ∖ *{*0*,*4*, ∞,T}, and has finite local* *monodromy³⁶ of order dividing* 2 *around the point y* = 4*.* <u>x</u> *Conversely, if* 2*F* (*y*) *has the form (9.0.6), then* 2*F x* + *has the form (9.0.5),* *x −* 1 *and if F*(*y*) *has the analyticity properties on* P¹ ∖ *{*0*,*4*, ∞,T} spelled out in* (2)*,* <u>x</u> 1 *then F x* + *has the analytic continuation property on* P ∖ *{*0*,*1*,S, ∞}.* *x −* 1

*Proof.* The function-theoretic claims follow directly from Galois theory and the fact that *x 7→ w*(*x*) is the automorphism of *Y* (2) over *Y₀*(2). Hence it suffices to establish the claims concerning integrality. Property (1) is clear from the integral coefficients in the expansion *w*(*x*) *n* = (Q*−*1) *n* *x* *n* (1 *− x*) *−n* *∈ x* *n* ZJ*x*K together with the remark *r* that the denominator type*i*=1[1*,...,cin*] is nested by division under *n 7→ n* + 1. Let *x* and *y* be related by the identity (9.0.4). Since both the elementary symmetric functions in *x* and *w*(*x*) = *x/*(*x −* 1) are equal to *y* = *x* + *w*(*x*) = *xw*(*x*), we may define polynomials *Pn*(*y*) by the rule

*Pn*(*y*) := *x* *n* + (*x/*(*x −* 1)) *n*

*.* (9.0.7)
Then *P₀*(*y*) = 2, *P₁*(*y*) = *y*, and there is the elementary recurrence

## Pn(y) = yPn−1(y) − yPn−2(y).

We find that *Pn*(*y*) has degree *n* and vanishes at P *y* = 0 to order *⌈n/*2*⌉*. Let us suppose now that we have a function Q *f* (*x*) = *Anx* *n* whose coefficients *An*are *r* rational numbers with *an*:= *An i*=1[1*,...,cin*] *∈* Z. Then, in property (2) under proof, we exploit the assumption *f* (*w*(*x*)) = *f* (*x*) to write

<u>x</u> X X*n* *f* (*x*) + *f* = 2*F* (*y*) = *AkPk*(*y*) =: *Bny.* *x −* 1

The middle equality defines a legitimate QJ*y*K series since *Pk*(*y*) is divisible by *y* *⌈k/*2*⌉*, and it can be taken as a definition. To be more precise, all the nonzero co- efficients of the polynomial *Pk*(*y*) occur in the degree range [*k/*2*,k*], and they are integers. Thus *Pk*(*y*) contributes to the *y* *n* term only for *k ∈* [*n,*2*n*], and Q*r*<u>x x²</u> *b* *n*:= *Bn i*=1[1*,*2*,...,*2*cin*] *∈* Z. Conversely, since *x* + =*,* if we write *x −* 1 *x −* 1

X X <u>x</u>*k*X <u>x²</u>*k* *Anx* *n* = *Bkx* + = *Bk* *k* *,* *x −* 1 (*x −* 1)

then the terms on the right-hand side contributing to *An*occur only for *k ≤ n/*2. □

Motivated by this lemma, we have the following:

36In this generality, by a “finite local monodromy of order dividing 2” we simply mean that if *γ* : (0*,*1] *→* P1∖ *{*0*,*4*, ∞,T}* is any path with origin lim*t→*0+*γ*(*t*) = 0, and *π* is a simple loop around *y* = 4 in P1∖ *{*0*,*4*, ∞,T}* based at the endpoint *γ*(1), then the analytic continuations of *f* (*y*) at the ends of the concatenated paths *γ* and *π*2*· γ* are equal. This, of course, agrees with the usual notion in the special (finite-dimensional) case of a local system on P1∖ *{*0*,*4*, ∞,T}*.

Definition 9.0.8. Let *F* (*x*) *∈* QJ*x*K. We define the plus and minus *symmetrization* functions *F* +

(*y*) and *F* *−*
(*y*) to be the elements of QJ*y*K such that
+<u>x</u> *F* (*y*) = *F* (*x*) + *F,* *x −* 1 (9.0.9) *−*<u>x x</u> *F* (*y*) = *x − F* (*x*) *− F,* *x −* 1 *x −* 1

<u>x x²</u> where *y* := *x* + =. *△* *x −* 1 *x −* 1

We connect these symmetrizations to the analytic resolvents *φ* *∗* *f ∈ O*(D) in the context of the arithmetic holonomy bounds. We firstly introduce an *ad hoc* definition (which will only be used in Lemma9.0.13):

Definition 9.0.10. A *holonomic descent datum* is a tuple

## Rf= UY(2),Σ⁰Y (2),Σ¹Y (2),f

consisting of:

(1)A contractible open neighborhood 0 *∈ UY*(2)*⊂* C ∖ *{*2*}* which is invariant under the involution *w*.
(2)Finite subsets Σ⁰
*Y* (2) *⊂ UY*(2)and Σ¹ *Y* (2) *⊂ Y* (2) = C∖*{*0*,*1*}*, both invariant under the involution *w*.

(3)A holomorphic function *f ∈ O UY*(2)which is *w*-invariant (*f* (*w*(*x*)) = *f* (*x*)) and analytically continuable as a holomorphic function along all paths in P¹ ∖ *{*0*,*1*,*Σ⁰
*Y* (2) *,*Σ¹ *Y* (2) *, ∞}*.

To every such datum *Rf*, we attach a *quotient datum*

*QF* = *UY₀*(2)*,*Σ⁰*Y* 0

(2)*,*Σ¹*Y*0(2)*,F*
as follows. By expressing the *w*-invariant power series expansion *f* (*x*) *∈* CJ*x*K formally into *y* := *x* + *w*(*x*), we have attached as³⁷ in Lemma9.0.3a unique formal power series *F* (*y*) = *Ff*(*y*) *∈* CJ*y*K such that

<u>x</u> *F* (*y*) = *F* (*x* + *w*(*x*)) = *F x* + = *f* (*x*)*.* (9.0.11) *x −* 1

In a similar manner, we define Σ⁰ *Y* 0

(2), Σ¹ *Y* 0
(2), and *UY₀*(2)to be the images of Σ⁰
*Y* (2), Σ¹ *Y* (2), and *UY*(2), under the map

<u>x</u> *x 7→ y* := *x* + *w*(*x*) = *x* + *x −* 1 of (9.0.4). *△*

For brevity we also adopt the following definition, which formalizes the idea of the univalent leaves from Proposition2.9.3.

Definition 9.0.12. Consider two pointed Riemann surfaces (*D,O*) and (*X,P*) and an open neighborhood *P∈U⊂X*. A holomorphic mapping *φ* : (*D,O*) *→* (*X,P*)

37Except that, now in the analytic context, we can assume *f ∈* CJ*x*K rather than *f ∈* QJ*x*K; the proof, of course, is the same.

*has a univalent leaf over U at O* if *φ* maps the connected component of *φ* *−*1

(*U*)
containing *O* conformally isomorphically onto *U* :

*−*1 *≃* *φ* : *φ* (*U*) *O* *−→ U.*

We refer to *φ* *−*1

(*U*) *O* *⊂ D* itself as the univalent leaf (at *O* over *U*). *△*
Lemma 9.0.13. *Let Rfbe a holonomic descent datum with quotient QF. Let φY* (2) *be a holomorphic mapping that obeys*

*φY* (2): D *→* C ∖ *{*1*,*Σ¹*Y* (2)*}, φ* *−* *Y* 1

(2)
(0) = *{*0*},*
*and which has a univalent leaf φ* *−* *Y* 1

(2) *UY*(2)*over UY*(2)*at* 0 *∈* D *containing*
0 *all the pre-images of* Σ⁰ *Y* (2) *under φY* (2)*.* *Suppose that* *w*(*φY* (2)(*z*)) = *φY* (2)(*−z*)*.* (9.0.14)

*The pullback φ* *∗* *Y* (2) *f is holomorphic on* D*. If φY*0(2)*is the holomorphic map* *√ √* *φY*0(2)(*z*) := *φY* (2)*z* + *φY* (2)*− z ∈O*(D)*,* (9.0.15)

*then:*

*(1) φ* *−* *Y* 0 1(2)
(0) = *{*0*}.*
*(2)The range of φY*0(2)*omits* Σ¹
*Y* 0

(2) *.*
*(3)The ramification indices of φY*0(2)*are even at all points of the fiber φ*
*−* *Y* 0 1(2)

(4)*.*
*(4)The neighborhood UY₀*(2)*∋* 0 *is a contractible domain, and φY*0(2)*has a* *univalent leaf over UY₀*(2)*at* 0 *∈* D*, which furthermore contains all the* *pre-images of* Σ*Y*0(2)*under φY*0(2)*.*
*(5) F |UY* 0 (2)
*∈O UY₀*(2)*is holomorphic, and the following relation holds:* *√ √* *F φY*0(2)(*z*) = *f φY* (2)( *z*) = *f w φY* (2)( *z*) *√ √* (9.0.16) <u>f φY (2)( z) + f φY (2)(− z)</u> = *∈O*(D)*.* 2

*In particular, the pullback of F by φY*0(2)*is holomorphic on* D*.*

*Conversely, every holomorphic mapping φY*0(2)*∈O*(D) *obeying the conditions* (1) *through* (4) *determines through* (9.0.15) *a unique pair φY* (2)*,w ◦ φY* (2)*of holo-* *morphic mappings*

*φ* : D *→* C ∖ *{*1*,*Σ¹*Y* (2)*}, φ* *−*1

(0) = *{*0*}*
## subject to w(φ(z)) = φ(−z).

*Proof.* The holomorphy of *φ* *∗* *Y* (2) *f* on D follows directly from Proposition2.9.3

with Ω := *φ* *−* *Y* 1

(2) (*UY*(2)), as *f ∈O UY*(2). We observe that *UY₀*(2)— a domain, 0
by the open mapping theorem — is also a topological disc, as *UY*(2)*⊂* C ∖ *{*2*}* while the map *y* := *x²/*(*x −* 1) has *x ∈{*0*,*2*}* for its only ramification points, with branching values *y ∈{*0*,*4*}*. Assume now the symmetries *f* (*x*) = *f* (*w*(*x*)) and *w*<u>(φ</u>*Y* (2)(*z*)) = *φY* (2)(*−z*), and define the manifestly holomorphic map *φY*0(2)*∈O*(D) by (9.0.15). It is the

*w*(*φY* (2)(*z*)) = *φY* (2)(*−z*) symmetry that allows to descend the analytic data to the *Y₀*(2) picture, as the plus-symmetrization of *φY* (2): *√ √* *φY*0(2)(*z*) := *φY* (2)*z* + *φY* (2)*− z ∈O*(D) *√ √* = *φY* (2)*z* + *w φY* (2)*z* *√* 2 (9.0.17) <u>φY (2)( z)</u> = *√.* *φY* (2)( *z*) *−* 1

The second line — together with the definitional fact that Σ¹ *Y* (2) is the full inverse image of Σ¹ *Y* 0

(2) under the double covering map *y* = *x*+*w*(*x*) — shows that the range
of *φY*0(2)omits the set Σ¹ *Y* 0

(2), as *φY* (2)omits the corresponding set Σ¹
*Y* (2). The third line shows that *φY*0(2)satisfies *φ* *−*1

(0) = *{*0*}* and has even ramification indices at all
points in the fiber *φ* *−* <u>Y</u> 0 1(2)

(4) = *φ* *−* *Y* 1
(2)
(2). Applying *F* (*x* + *w*(*x*)) = *f* (*x*) = *f* (*w*(*x*))
*√* for the *x* = *φY* (2)( *z*) given on the second line in (9.0.17), we get (9.0.16), and in particular the holomorphy of *φ* *∗* *Y* 0

(2) *F ∈O*(D). Lastly, the holomorphy *F |UY*
0 (2) *∈* *O UY₀*(2)follows directly from the corresponding holomorphy *f |UY*(2)*∈O UY*(2) thanks to the defining equation *F* (*x* + *w*(*x*)) = *f* (*x*) and the definition of *UY₀*(2)as the *x* + *w*(*x*) image of *UY*(2). For the converse, we get by the formal binomial expansion — choosing any branch for the square root signs — a power series *φY* (2)*∈* CJ*z*K from resolving the quadratic relation on the third line in (9.0.17) with *z* changed to *z²*: 2 p p <u>φY0(2)(z) + φY0(2)(z²) · φY0(2)(z²) − 4</u> *φY* (2)(*z*) :=*.* (9.0.18) 2

The conditions on *φ* *−* *Y* 0 1(2)

(0) = *{*0*}* and on even ramification indices for *φY*0(2)
along *φ* *−* *Y* 0 1(2)

(4) show that the formal function (9.0.18) is in fact holomorphic on a
neighborhood of D, and satisfies *φ* *−* *Y* 1

(2)
(0) = *{*0*}* and *w φY* (2)(*z*) = *φY* (2)(*−z*).
The other choice of the square roots sign in (9.0.18) leads to the argument sign swap *φY* (2)(*−z*), and the pair *φY* (2)*,w ◦ φY* (2)is uniquely determined from *φY*0(2) and satisfies (9.0.17), whence the range property *φY* (2): D *→* C ∖ *{*1*,*Σ¹ *Y* (2) *}* is also inherited. □

We spell out as a separate corollary the case that we will use of analytic pull- backs of the hauptmodul map (9.0.1). This should be regarded as a stacky version for *Y₀*(2) of Proposition2.9.3on overconvergence.

Corollary 9.0.19. *Consider an arbitrary power series F ∈* CJ*y*K *that defines* *a holomorphic function on a contractible open neighborhood* 0 *∈ UY₀*(2)*⊂* C ∖ *{*4*}. Suppose* Σ⁰ *Y* 0

(2) *⊂ UY₀*(2)*and* Σ¹
*Y* 0

(2) *⊂* C *are finite subsets such that F*(*y*)
*continues analytically as a holomorphic function along all paths in y ∈* P¹ ∖ *{*0*,*4*,*Σ⁰ *Y* 0

(2) *,*Σ¹*Y* 0(2) *} and has around y* = 4 *a finite local monodromy of order di-*
*viding* 2*. Let h* : D *→* C *be the map* (9.0.1)*.* *Then, under any holomorphic mapping φY*0(2): D *→* C∖Σ¹ *Y* 0

(2) *that has a*
*univalent leaf over UY₀*(2)*at* 0 *∈* D *containing φ* *−*1 Σ⁰ *Y* 0

(2) *, and which factors*
*as a composition φY*0(2)= *h ◦ ψY*0(2)*for some holomorphic ψY*0(2): D *→* D *with ψ* *Y* *−* 0 1(2)

(0) = *{*0*}, the pullback of F is holomorphic: φ*
*∗* *Y* 0

(2) *F ∈O*(D)*.*

*Proof.* Define *UY*(2):= *y* *−*1 *UY₀*(2)as the full inverse image under the map *y* := *x* + *w*(*x*) = *x²/*(*x −* 1). Since 4 *∈/ UY₀*(2), this neighborhood *UY*(2)*∋* 0 is also

contractible. Setting also *f* (*x*) := *F* (*y*) = *F* (*x* + *w*(*x*)) and Σ⁰ *Y* (2) := *y* *−*1 Σ⁰ *Y* (2),

Σ¹ *Y* (2) := *y* *−*1 Σ¹ *Y* (2), we have thus constructed a holonomic descent datum *Rf*

with quotient *QF* = *UY₀*(2)*,*Σ⁰ *Y* 0

(2) *,*Σ¹ *Y* 0
(2) *,F*.
Since (with our assumptions on *ψY*0(2)) the maps of the form *φY*0(2)= *h ◦ ψψY* 0 (2) satisfy the conditions (1) through (4) in Lemma9.0.13, the converse direction of the lemma then constructs a holomorphic mapping *φY* (2): D *→* C ∖ *{*1*,*Σ¹ *Y* (2) *}* with *φ* *−* *Y* 1

(2)
(0) = *{*0*}* and *w φY* (2)(*z*) = *φY* (2)(*−z*), and inducing a conformal *−*1 *≃*
isomorphism *φ* *Y* (2) *UY*(2) 0 *−→ UY*(2): a univalent leaf over *UY*(2)at 0 *∈* D. The forward direction of Lemma9.0.13now proves the holomorphy *φ* *∗* *Y* (2) *f ∈ O*(D) together with the symmetrization relation (9.0.16), which in particular manifests the holomorphy *φ* *∗* *Y* 0

(2) *F ∈O*(D). □
Basic Remark 9.0.20. We combine and interpret Lemmas9.0.3and9.0.13as follows. For the remainder of our paper, we will consistently reserve the letter *y* to denote the covering *y* := *x²/*(*x −* 1). Suppose given a Q(*x*)-vector space *H* generated by QJ*x*K power series of the arithmetic type (9.0.5), holomorphic on some neighborhood *UY*(2)*∋* 0, and analytically continuing as holomorphic functions along all paths in P¹ ∖ *{*0*,*1*,S, ∞}*. Lemma9.0.3then constructs a corresponding Q(*y*)- vector space *H* *w*=1 over Q(*y*) of functions on P¹ ∖ *{*0*,*4*,T, ∞}*, with at most Z*/*2 local monodromy around *y* = 4, and satisfying the arithmetic condition (9.0.6). Moreover, from basic Galois theory, we have

dimQ(*x*)*H* = dimQ(*y*)*H* *w*=1

*.* (9.0.21)
*−* <u>x</u> Explicitly, we have dimQ(*y*)(Q(*x*)) = 2 with a basis given by 1 and *y* = *x −*. *x −* 1 There is an isomorphism of Q(*y*)-vector spaces *H* = *H* *w*=1 *⊕H* *w*=*−*1 given by

+ *− −*<u>x x</u> *F* (*x*) *7→ F* (*y*)*,F* (*y*)*/y* = *F* (*x*) + *F,F*(*x*) *− F,* *x −* 1 *x −* 1

and an isomorphism *H* *w*=1 *→H* *w*=*−*1 given by multiplication by *y* *−*. Hence

*w*=1<u>1</u> dimQ(*y*)*H* = dimQ(*y*)*H* = dimQ(*x*)*H.* 2 One can now ask what happens (for example) to a holonomy bound of the form: RR <u>T2</u> <u>log |φ(z) − φ(w)| µHaar(z)µHaar(w)</u> dimQ(*x*)*H≤* *′* *,* (9.0.22) log *|φ* (0)*|− σ*

when translated from the *Y* (2) or Q(*x*) domain into the *Y₀*(2) or Q(*y*) domain? The answer to this question is that the corresponding bounds (9.0.22) are, like the dimensions (9.0.21) themselves, also equivalent in the framework of Theorem2.5.1. Firstly, we need to make precise what we mean by the *Y* (2) versus the *Y₀*(2) do- main in the context of formal-analytic arithmetic surfaces and arithmetic holo- nomy bounds. This is the content and purpose of Lemma9.0.13. Coming from the setting of § 2.9.5, “using the *Y* (2) domain” refers to the holomorphic mappings

*φ* = *φY* (2): D *→* C∖*{*1*}* = *Y* (2)*∪{*0*}* with *φ* *−*1

(0) = *{*0*}*, and therefore factorizing
as

*φY* (2)= *λ ◦ ψY* (2)*,*

where *ψY* (2): D *→* D is a holomorphic map still having *ψ* *Y* *−*

(2) 1
(0) = *{*0*}*. The
proof of this factorization (cf. [Car54, §§ 4.11, 4.12] for the details) reduces to the fact that *τ 7→ λ*(*τ*), *τ* : H *→* P¹ ∖ *{*0*,*1*, ∞}* is a universal covering map at *τ* (*i*)=1*/*2. On the other hand, the basic properties of the modular lambda map also include *λ*(*τ* + 1) = *λ*(*τ*)*/*(*λ*(*τ*) *−* 1) in the *τ ∈* H domain, that is *λ*(*−q*) = *w*(*λ*(*q*)) in the *q* = *e* *πiτ* *∈* D domain. Therefore, if we impose the condition *ψY* (2)(*−z*) = *−ψY* (2)(*z*) on the map *ψY* (2), then the involution *w* acts *≃* as *w*(*φY* (2)(*z*)) = *φY* (2)(*−z*). In the special case that *ψY* (2): (D*,*0) *−→* (Ψ*,*0) is the Riemann map of a contractible domain Ψ with 0 *∈* Ψ *⊂* Ψ *⊂* D, this condition simply amounts to asking for the domain Ψ to be symmetric across the origin. We further assume that the open neighborhood *UY*(2)of the origin meets the condi- *−*1 *≃* tions of Lemma9.0.13: namely, *w UY*(2)= *UY*(2), and *φ* *Y* (2) *UY*(2) 0 *−→ UY*(2) is a univalent leaf of *φY* (2)at 0 *∈* D containing all pre-images of Σ⁰ *Y* (2). We note that this property implies, but is stronger than, the corresponding property for the inner map *ψY* (2)in the factorization *φY* (2)= *λ ◦ ψY* (2). We are now in the realm of Lemma9.0.13, where we may look for a decomposi- tion *S* = Σ⁰ *Y* (2) *⊔*Σ¹ *Y* (2) with Σ⁰ *Y* (2) *⊂ UY*(2)and *φY* (2): D *→* C ∖*{*1*,*Σ¹ *Y* (2) *}*. Under these conditions, we obtain from *φY* (2)a map *φY*0(2)such that *φ* *∗* *Y* (2) *f* and *φ* *∗* *Y* 0

(2) *F*
are meromorphic on D for any *f ∈H* or *F ∈H* *w*=1 respectively. It is with these choices *φY* (2)and *φY*0(2)for the analytic mapping *φ*, and with correspondingly the terms *σ* := *τ*(b), resp. *σ* := *τ*(2b) = 2*τ*(b) under the formu- lation of Theorem2.5.1, that we are comparing the holonomy quotients (9.0.22) under the dictionary supplied by Lemma9.0.3. We now substantiate our claim that these two quotients (9.0.22) are exactly equal. The preceding analysis relies on the fact that the map *Y* (2) *→ Y₀*(2) of algebraic stacks is ´etale. On the other hand, as the branched double covering of rational algebraic curves *X*(2) *→ X₀*(2) is totally ramified over the center *h* = 0 (the cusp *τ* = *i∞*) of our formal function expansions, it follows by the projection formula in Lemma7.4.5that *both* the corresponding integral and conformal radius terms on the *Y₀*(2) version of the holonomy quotient (9.0.22) are exactly scaled by the degree of that covering (which in our case is equal to two). In our basic situation, we can see this in a very direct and explicit way as follows. Let us write *H*(*τ*) for the hauptmodul *h* evaluated at *e²* *πiτ*, and *L*(*τ*) for *λ* evaluated at *e* *πiτ*, both with *τ* in the upper half plane H. If *ψY* (2)(*e* *iθ* ) = *e²* *πiτ* with *τ ∈* H, then, making some (consistent) choice of square roots, we have

*φY*0(2)(*e* *iθ* ) = *h*(*e²* *πiτ* ) = *H*(*τ*)*,*

whereas

*iθ/*2 *πiτ iθ/*2<u>L(τ)</u> *φY* (2)(*e*) = *λ*(*e*) = *L*(*τ*)*, φY* (2)(*−e*) = *L*(*τ* + 1) =*.* *L*(*τ*) *−* 1

In particular, the *Y* (2) integral involving log *|L*(*τ*) *− L*(*σ*)*|* becomes, after dividing the integral up into four pieces, an integral of

<u>L(τ)</u> log *|L*(*τ*) *− L*(*σ*)*|* + log *− L*(*σ*) *L*(*τ*) *−* 1 *L*(*σ*) *L*(*τ*) *L*(*σ*) + log *L*(*τ*) *−* + log *−.* *L*(*σ*) *−* 1 *L*(*τ*) *−* 1 *L*(*σ*) *−* 1

But now (using only the multiplicativity property of the logarithm and some ele- mentary algebra) this is exactly

<u>L(τ) L(σ)</u> 2 log *L*(*τ*) + *− L*(*σ*) *−* = 2 log *|H*(*τ*) *− H*(*σ*)*|.* *L*(*τ*) *−* 1 *L*(*σ*) *−* 1

Taking into account the factors of 2 coming from the various scalings, this means that the integral in the *Y₀*(2) domain is *precisely double* the integral in the *Y* (2) domain. On the other hand, the conformal radius is also squared (this is clear for the factors of *ψY* (2)and *ψY′*(2)together with the equality *|h* *′*

(0)*|* = 256 = *|λ*
*′*

(0)*|* 2 ),
and so the logarithm of the conformal radius is also doubled. At the same time, in P*r* the context of Lemma9.0.3, the invariant *σ* =*i*=1*ci*is *also* doubled, and so is the invariant *τ*(b) in the context of Theorem2.5.1. In summary, the bound (9.0.22) applied to dimQ(*x*)*H* and dimQ(*y*)*H* *w*=1 (which are equal by equation (9.0.21)) gives the same result in both cases. This therefore gives a (rough) equivalence between these two problems on both the arithmetic and the analytic sides. However, it is also important to note is that this crisp equivalence of the bounds only applies to the framework of the crude denominator types as stated in Theorem2.5.1or Lemma9.0.3, and that there *is* still a difference once we start to consider refined denominators data, such as with the *τ* *♯* from the added integrals in § 6. We shall see in § 10.3that it can then be advantageous to perform the *φY* (2)⇝ *φY*0(2)analytic descent passage that we detailed in this Basic Remark. *△*

10. Pure functions on P¹ ∖ *{*0*,*1*, ∞}* and on P¹ ∖ *{*0*,*4*, ∞}*
The goal of this section is to write down a number of *G*-functions with nice integrality properties on P¹ ∖ *{*0*,*1*, ∞}*, and then, using the translation discussion in § 9, on P¹ ∖ *{*0*,*4*, ∞}* as well, where the point *y* = 4 should be though of as an elliptic point of order 2. In terms of local systems on an orbifold, the proper way to think of these domains is as the modular curves *Y* (2) in the coordinate *x* = *λ*, and respectively, *Y₀*(2) in the coordinate *y* = *x²/*(*x −* 1) = *λ²/*(*λ −* 1) = *h*.

10.1. Five functions of type [1*,...,n*]
2 on P¹ ∖ *{*0*,*1*, ∞}*. There are four ob- vious Q(*x*)-linearly independent *G*-functions we can write down on P¹ ∖ *{*0*,*1*, ∞}*

with denominator type *τ* = [1*,*2*,*3*,...,n*] 2. Namely:

*A₁*(*x*) = 1*,* X *∞* <u>x</u> *n* *A₂*(*x*) = *−*log(1 *− x*) =*,* *n*=1 *n*

X *∞* <u>x</u> *n*(10.1.1) !2

*A₃*(*x*) = log²(1 *− x*) =*,* *n*=1 *n*

X *∞* <u>x</u> *n* *A₄*(*x*) = Li₂(*x*) = 2 *.* *n*=1 *n*

Clearly *A₂*(*x*) additionally has type *τ* = [1*,*2*,*3*,...,n*], and *A₃*(*x*) has denominator
type [1*,*2*,...,n*][1*,*2*,...,n/*2]. These functions are linearly independent over Q(*x*).
Using symmetrizations, we also obtain 4 linearly independent functions over Q(*y*). These can be given explicitly as follows:

*B₁*(*y*) = 1*,* X *∞* <u>(n − 2)!n!</u> p *√* <u>y</u> *B₂*(*y*) = 2*y* *n* *·* = 2*y −* 2 *y*(4 *− y*) arcsin *n*=2 (2*n*)! 2

X *∞* <u>(n − 1)!</u> 2 *√* *B₃*(*y*) = *y* *n* *·* = 2 arcsin( *y/*2) 2

*n*=1 (2*n*)!

*−*<u>x x</u> *B₄*(*y*) = Sym Li₂(*y*) = *x −* Li₂(*x*) *−* Li₂ *x −* 1 *x −* 1 (10.1.2) *√* <u>y</u> p Z arcsin <u>2</u> = *−* 2 *y*(4 *− y*) *y* X *∞* <u>y</u> *n*+1 X*n* 2*k* 2*n −* 2*k* <u>1</u> !

= 4 *·* *n* 2 *n*=0 16 *k*=0 *k n − k* (2*k −* 1)(2*n −* 2*k* + 1)

4*y²* 31*y³* 389*y⁴*
= *−* 4*y* + + + +*....*
9 900 88200

These functions all have denominator type subsumed by [1*,*2*,...,*2*n*] 2 (for a more precise description, see Lemma10.2.2and Remark10.2.3). We spent a possibly embarrassing period of time believing that the four func- tions *A₁*(*x*)*,...,A₄*(*x*) spanned the Q(*x*)-vector space of functions on P¹∖*{*0*,*1*, ∞}* with denominator type *τ* = [1*,*2*,...,n*] 2. However, there is also a fifth function one can write down. It arises more naturally in the Q(*y*)-domain, namely as

X *∞* <u>(n − 1)!</u> 2 1*/*211 <u>y</u> *B₅*(*y*) = *y* *n* *·* = *y ·*3*F₂*;*.* (10.1.3) *n*=1 (2*n −* 1)! *·* (2*n −* 1) 3*/*2 3*/*2 4

The function *B₅*(*y*) arises in Nesterenko’s approximations [Nes16] to Catalan’s con- stant *G* = *L*(2*,χ−*4) [Cat1882] in association with the equality

## B₅(4) = 8G (10.1.4)

due to Nielsen [Nie1909, page 166]. Here *B₅*(*y*) is of type [1*,*2*,*3*,...,*2*n*] 2 (and even somewhat better than this, see Lemma10.2.2). One can easily define a correspond- ing function

1*/*211 <u>1 x</u> *A₅*(*x*) = *J*(*x*) = *x ·*3*F₂*; *x* + (10.1.5) 3*/*2 3*/*2 4 *x −* 1

on P¹ ∖ *{*0*,*1*, ∞}* with denominator type *τ* = [1*,*2*,*3*,...,n*] 2, which we originally missed! If 2<u>d² d</u> *L* = 2*x*(1 *− x*) 2 + (2 *− x*)(1 *− x*) + 1*,* *dx dx* then *LJ*(*x*) = 2 *−* 2*x*. We also see that

<u>dJ(x)</u> 2*x*(*x −* 1) *− xJ*(*x*) = 2(1 *− x*) log(1 *− x*)*.* (10.1.6) *dx* From the differential equation we see that *J*(*x*) is defined on P¹∖ *{*0*,*1*, ∞}*. The solutions to the homogenous differential equation *L*(*F*) = 0 are given by *√* *A*(*x*) = 1 *− x,* *√* *√ √* <u>1</u> *√* <u>1 + 1 − x</u> *B*(*x*) = 1 *− x ·* arctanh( 1 *− x*) = *·* 1 *− x ·* log *√.* 2 1 *−* 1 *− x* Using the method of variation of parameters, an explicit solution to the ODE is given by *H*(*x*) defined as follows: *√ √ √ √ √* 2 1 *− x·*arctanh( 1 *− x*) log(*−*1+*x*)*−*2 1 *− x −*Li₂ *−* 1 *− x* + Li₂ 1 *− x,*

and, having made suitable choices for the various analytic continuations of these terms, one can write

<u>π²</u> *J*(*x*) = *H*(*x*) *−* 2*πiB*(*x*) + *A*(*x*)*.* 2 In retrospect, an easier (if equivalent) way to write a new Q(*x*)-linearly independent function (that gives the same span as *J*(*x*)) while remaining entirely on P¹ ∖ *{*0*,*1*, ∞}* is to consider the integral: Z*x* <u>1 log(1 − t)</u> *√ √ dt.* (10.1.7) 1 *− x*0*t* 1 *− t*

What is surprising in this formulation is the unexpected lack of extra powers of 2 in the denominators of the Taylor series expansion of (10.1.7). While the individual *√* R<u>log(1−x)</u> factors 1*/* 1 *− x* and *x√*1*−x* *dx* have 2-adic convergence discs *|x|*2*<* 1*/*4 at *x* = 0, their product overconverges to the full unit open 2-adic disc *|x|*2*<* 1.

Remark 10.1.8. One can prove that the *k ∈* N*>*0for which the Taylor series of Z*k−*1 <u>1 log (1 − x)</u> *√ √ dx* (10.1.9) 1 *− x x* 1 *− x*

converges on the 2-adic unit disc *|x|*2*<* 1 are exactly the positive even integers, and that for these *k*, the Taylor expansion belongs to Z*k−*1 X *∞ n* 1 log (1 *− x*) *x* *Jk*(*x*) := *√ √ dx ∈* *k*

Z*.*
1 *− x x* 1 *− x* *n*=1 [1*,...,n*]

This defines a sequence *J₂,J₄,J₆,...* (with *J₂* = *J*) of *G*-functions holonomic on P¹∖ *{*0*,*1*, ∞}*, of denominator types *x* *n* */*[1*,...,n*] *∗*, and independent over the mul- tiple polylogarithm ring § 10.3. *△*

10.2. Added integrations. We define two more functions *B₆*(*y*) and *B₇*(*y*) as follows:
Z Z *√*2 X *∞* 2 *B₃*(*y*) 2 arcsin( *y/*2)*n*(*n −* 1)! *B₆*(*y*) = *dy* = *dy* = *y ·,* *y y* *n*=1 *n*(2*n*)! Z (10.2.1) <u>B₄(y)</u> *B₇*(*y*) = *dy.* *y* We have:

Lemma 10.2.2. *The denominator types of Bi*(*y*) *for i* = 1*,...*7*, as defined in* *equations (10.1.2), (10.1.3), and (10.2.1) are as follows:*

*(1) B₁*(*y*) *has trivial denominator type.*
*(2) B₂*(*y*) *has denominator type* [1*,*2*,,...,*2*n*]*.*
*(3) B₃*(*y*) *has denominator type* [1*,*2*,...,*2*n*]*n.*
*(4) B₄*(*y*) *has denominator type* [1*,*2*,,...,*2*n*]
2 *.*

*(5) B₅*(*y*) *has denominator type* [1*,*2*,,...,*2*n*](2*n −* 1)*, and thus in particular* *of denominator type* [1*,*2*,...,*2*n*]
2 *.*

*(6) B₆*(*y*) *has denominator type* [1*,*2*,...,*2*n*]*n², and thus in particular of de-*
*nominator type* [1*,...,n*][1*,...,*2*n*]*n, and* a fortiori [1*,*2*,...,*2*n*]
2

*n.*
*(7) B₇*(*y*) *has denominator type* [1*,*2*,,...,*2*n*]
2

*n.*
*Proof.* This follows in the case of *B₄*(*y*) from Lemma9.0.3, and in the case of *B₇*(*y*) from direct integration from the *n* = 4 case. For the remainder, it follows by direct computation since there is an explicit expression in terms of factorials for the general coefficient. □

Remark 10.2.3. In fact the denominators of these functions have a somewhat better type, namely the [1*,...,*2Q*n*] can be relaxed to *n*(*n −* 1) 2 *nn*. In practice this means that the prime product2*n/*3*<p<np* is absent from the [1*,...,*2*n*] part of these denominators. This remark seems to not make any improvement in the setup for TheoremA, but the possibility of canceling prime products could be useful to exploit in other contexts. *△*

We shall prove in § 12that the seven functions *Bi*(*y*) are linearly independent over Q(*y*).

10.3. The multiple polylogarithm ring. (This section is more of an extended aside and can be omitted on first reading.) Over P¹ ∖ *{*0*,*1*, ∞}*, a basic construc- tion of *G*-functions of type [1*,...,n*]
*•* is supplied by the single variable multiple polylogarithm functions X <u>x</u>*n*1 Li*k*1*,...,kd*(*x*) = *k* 1 *k*2*kd*

*.* (10.3.1)
*n* 1 *>n*2*>...>nd* *n₁ n₂ ··· n* *d* Of these, the following eight functions form a maximal Q(*x*)-linearly independent set with type *n*[1*,...,n*] 2 :

1*,* Li₁*,* Li₁*,*1*,* Li₂*,* Li₁*,*1*,*1*,* Li₁ *·* Li₂*,* Li₁*,*2*,* Li₃*.* (10.3.2)

In Remark10.1.8, we found that the multiple polylogarithms do not exhaust all the P¹ ∖ *{*0*,*1*, ∞}* functions of the type [1*,...,n*] *•*, and in particular, that we can add to (10.3.2) a ninth independent function (10.1.7) of the [1*,...,n*] 2 type. By symmetrization, these nine Q(*x*)-linearly independent functions go to nine Q(*y*)- linearly independent functions on P¹ ∖ *{*0*,*4*, ∞}* with Z*/*2 local monodromies at the elliptic point *y* = 4. However, whereas in Lemma9.0.3we proved that the two symmetrization operations *F* (*x*) ⇝ *F* *±*

(*y*) take the type [1*,...,n*]
*σ* to the type [1*,...,*2*n*] *σ*, an examination of the polynomials (9.0.7) of the proof reveals that the plus symmetrization *F* + takes the integrated type *n*[1*,...,n*] *σ* to the integrated type *n*[1*,...,*2*n*] *σ*, but the minus symmetrization *F* *−* spoils the in- tegrated type *n*[1*,...,n*] *σ* into [1*,...,*2*n*] *σ*+1. This is why, as it turns out, the nine Q(*x*)-independent functions of type *n*[1*,...,n*] 2 on P¹ ∖ *{*0*,*1*, ∞}* go to only seven Q(*y*)-independent functions of type *n*[1*,...,*2*n*] 2 : the above *Bi*(*y*). A sim- ilar remark shall apply to § 12.1, where under a supposed Q-linear dependency among 1*,ζ*(2)*,L*(2*,χ−*3) we would get as many as 17 independent functions over *x ∈* P¹ ∖ *{*0*,*1*/*9*, −*1*/*8*,*1*, ∞}* with the integrated type *n*[1*,...,n*] 2 and holomor- phic at *{*0*,*1*/*9*, −*1*/*8*}* (only the above-listed nine of which really exist), but only 14 of the symmetrizations (seven of them genuine) have the corresponding integrated type *n*[1*,...,*2*n*] 2. One of the key ideas in our paper is that while — as explained in Basic Re- Q mark9.0.20— our holonomy bounds are equivalent for the data ( Q *φ*; [1*,...,*b*n*]) := *λ²/*(*λ −* 1)*,*[1*,...,*2*n*] 2
and (*φ*; [1*,...,*b*n*]) := *λ,* [1*,...,n*]
2, the integrated type Y (*φ*; *n* e
[1*,...,*b*n*]) := *λ²/*(*λ −* 1)*,n*[1*,...,*2*n*]
2

yields significantly better bounds than the integrated type Y (*φ*; *n* e
[1*,...,*b*n*]) := *λ,n*[1*,...,n*]
2;

so much so that the 14 functions in the former type turn out to be a far stronger constraint than the 17 functions in the latter type. We elaborate on this comparison in our next remark.

Remark 10.3.3. (This remark is best appreciated after reading the entire proof of TheoremA, although it still makes the most sense to place it in this section.) The above 17 functions of denominator type *n*[1*,...,n*] 2 fit into the following refined denominators scheme in Theorem6.0.2:

t 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b := 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1

## and the integrations vector

## e := (0,1,1,1,1,1,1,1; 0; 0,0,0,0,1,1,1,1).

The first eight entries here are indexed by the row (10.3.2), in precisely this or-

|der, where, in view of the term max|(e) in the definition (6.0.5) of τ|, we opt to|
|---|---|---|
|subsume Li₂ into the type n[1,...,n] and Li₃ into the type n[1,...,n]||. The ninth|
|entry is the function (10.1.7).|Finally, writing H (x) ∈ QJxK for the function in||

*i i* *♯* 2

Proposition11.1.8below, the eight last entries are the fictive functions

<u>x x</u>

|′ (x), H (x), H x − 1 Z H (x) − H (0)|′, H, x − 1 x − H (0) H x− 1|
|---|---|
|dx, x Z H (x) − H (0)|x x H − H (0) x− 1|
|dx, x − 1 x ♭ ♯ τ (b) + τ (1 + 3) · 0 + (5 + 7) ·|x − 1)-linearly independent and holonomic on P¹ (e) is built out of two pieces. For these denomi- 1 + (9 + 11 + 13 +|
|558 = 1. 93079584 ... 289 which improves over the crude main denominator cap we obtain here is even better than the corresponding value 191 1). But for the other piece ♯ τ (e) = 83711 / / 289 + 83711 / much inferior to the value 16603 the three additional functions are not nearly enough to compensate, as we now To look into the numerics of the holonomy quotients, we can choose the map G (z)), G : (D, 0) → disc inside D constrained by any simple closed contour that encircles the origin, precisely like the contours we study in § A. To be admissible, the contour must not λ ignore this point since it will only make the numerics worse. m RR log |φ (z) − φ (w) 2 T|2 17 σ = 2. § 13; for here we can further exploit the special integrated type ♯ τ (e) of τ 242760 = 0. 34483 ..., in (6.0.5) being a certain short interval containing the choice 242760 = 552431 / 242760 = 2 / 3920 = 2 · 2. ′ (D, 0), φ can be (for example) the Riemann mapping for the topological − 1 − 1 (1 / 9) and λ (= 17, is by the quotient | µ (z) µ (w Haar Haar|
|′|552431|

*H*

Z *dx,*

Z *dx,*

which turn out to be Q( ∖*{*0*,*1*/*9*, −*1*/*8*,*1*, ∞}*. Recall that *τ*(b; e) = nator types, we calculate

*♭*<u>... + 33) · 2</u> *τ* (b) =

=

The value for *τ* *♭*

(b)
*/*49 = 2*·* 1*.*948979*...* that we will use in R *n* of Li₁ = *dx/*(*x −* (b; e) we get

with the optimal *ξ ξ* = 57*/*40. In total here,

## τ(b; e) = 558.275626....

This is *very* 1173*...* in (13.0.6), and

explain. *φ* as the optimal map of the form

*φ*(*z*) := *λ*( (0) = 16*G* *′*

(0)*,*
## where concretely G

enclose any of the non-real fiber points in *−*1*/*8), but let us even Then the holonomy bound, which would have to compare to

<u>)</u>

*.* (10.3.4)
log 16 + log *|G* (0)*|−* 242760

Using a (lightly) optimized choice Gob(0*.*92*,*110*,*23) from the gobble contours de- fined in § A.2, we find that *|G* *′*

(0)*|* = 0*.*9163768*...* and the quotient (10.3.4) comes
out to approximately 22*.*7527, a rather long distance from the requisite threshold of 17. *△*

10.3.5. *Perspective on TheoremsAandC.* This is why we shall henceforth stick with the type *n*[1*,...,*2*n*]
2 functions *fi*(*y*) (such as the above *Bi*(*y*)), holonomic with singularities at *y* = *∞*, at *y* = 4 with a Z*/*2 local monodromy, and with all other singularities being overconvergent for the *fi*(*y*), and close enough to 0. In the application to TheoremsAandC, these latter “overconvergent” singularities turn out to be *{*0*, −*1*/*72*}*, as we find out in the next section. Armed with Theorem6.0.2, we will find in § 13that these singularities *{*0*, −*1*/*72*}* are indeed close enough to 0, and that a holonomy bound smaller than 14 can fortuitously be reached: prov- ing that such 14 independent functions cannot simultaneously exist. Ultimately, this contradicts the supposed Q-linear dependency among 1*,ζ*(2), and *L*(2*,χ−*3), where as many as 7 of the 14 functions arise from any such linear relationship via Lemma12.1.1.

11. Zagier’s sequences A and C
11.1. Definitions and basic properties. In this section, we construct a number of holonomic functions converging on the unit disc and extending to holomorphic functions on the universal cover of P¹ ∖ *{*0*,*1*/*9*, −*1*/*8*,*1*, ∞}*, and also on the uni- versal cover of (the orbifold/stack) P¹ ∖ *{*0*, −*1*/*72*,*4*, ∞}* where *y* = 4 is an elliptic point of order 2. Under the hypothesis that there is a Q-linear relation between 1, *ζ*(2), and *L*(2*,χ−*3), these functions would have rational coefficients and bounded denominator growth. These constructions all come — in a form very close to what is presented here — from a paper of Zagier [Zag09], but the sequences themselves were certainly considered before then in similar contexts, including in particular in [SB85], and the arguments required to prove the required identities were first observed by Beukers [Beu87]. They arise more or less as solutions to Picard–Fuchs equations associated to modular curves with precisely four cusps. The observa- tion that certain linear combinations of solutions in QJ*x*K whose coefficients are interesting periods are overconvergent (that is, extend analytically across the sin- gular point of the ODE closest to *x* = 0) was exploited by Beukers [Beu87] to give a reinterpretation of Ap´ery’s original proof that *ζ*(2) and *ζ*(3) are irrational. As Zagier notes, however, the particular functions we consider (associated to the sequences A and C in the notation of [Zag09]) — while giving sequences which converge to both *ζ*(2) and *L*(2*,χ−*3) — “do not converge quickly enough to yield the irrationality of the limit” ([Zag09, p. 360]). To be precise, these simultaneous approximations *un/qn→ L*(2*,χ−*3)*,vn/qn→ ζ*(2) converge at the rate *qn*
*−c* where *c* = log 9 2 + log 9 = 0*.*52349*...*, whereas, in the classical scheme for irrationality proofs, an exponent *c >* 1 would be required. And yet, these functions are precisely the required input in our method to prove the desired irrationality results, by ex- ploiting not simply the convergence properties of these functions on the unit disc *|x| <* 1, but also their analytic continuations beyond the boundary point *x* = 1. The following is standard, and can also be read off from [Zag09, Table 3, p. 357]:

## Lemma 11.1.1. The function

Y *∞* <u>(1 − q</u> *n*

<u>) (1</u> 4 <u>− q⁶</u> *n* <u>)</u> 8
*x* = *q* 2*n* 8 3*n* 4 = *q −* 4*q²* + 10*q³* +*...* (11.1.2) *n*=1 (1 *− q*) (1 *− q*)

*with q* = *e²* *πiτ* *defines a uniformization map*

*x* : *Y₀*(6) = H*/*Γ₀(6) *→* P¹ ∖ *{*0*,*1*/*9*,*1*, ∞}*

*taking the* Γ₀(6) *cusps τ* = *i∞,*0*,*1*/*3*,*1*/*2 *to the respective cusps x* = 0*,*1*/*9*,*1*, ∞.*

Note that one can formally invert this power series and write

*q* = *x* + 4*x²* + 22*x³* +*... ∈* ZJ*x*K*.* (11.1.3)

It follows that any power series in ZJ*q*K can be written formally as a power series in ZJ*x*K, and any power series in QJ*q*K can be written formally as a power series in QJ*x*K. Let <u>−3</u> *χ−*3(*n*) = *n* be the unique primitive character of conductor 3. Consider the theta function of the Eisenstein lattice Z[*ζ₃*]: X2 2 *θ* *−*3(*τ*) := *q* *m* +*mn*+*n* *.* *m,n∈*Z

This is a weight one modular form of level Γ₀(3), and incidentally also an Eisenstein series  

|∞|||
|---|---|---|
|n=1|d|n −3 ∞ −3 n=1|∞ −3 n=1|

X X *θ* *−*3(*τ*) = 1 + 6  *χ* (*n*)*qn∈ M₁*(Γ₀(3)*,χ* *−*3)*.*

On Γ₀(6), we get the weight one Eisenstein series X *n* X 2*n* *θ* *−*3(*τ*) + *θ−*3(2*τ*) *χ* (*n*)*q χ* (*n*)*q* *A* := = 1 + 3 *n* + 3 2*n* 2 1 *− q* 1 *− q*

= 1 + 3*q* + 3*q²* + 3*q³* +*... ∈ M₁*(Γ₀(6)*,χ−*3)*.*

Further we have these weight three Eisenstein series in *M₃*(Γ₀(6)*,χ−*3):  

||∞|d−1|
|---|---|---|
||n=1|−3|
|∞||n ∞|
|n=1|d|n −3|n=1|

X X  (*−*1) *χ* (*n/d*)*d²* *qn* *d|n*

and     X X X X  *χ* (*d*)*d²* *q −*  *χ* *−*3(*d*)*d²* *q²n.* *d|n* Let us write them respectively as *θ²B* and *θ²C*, where *θ* = (2*πi*) *−*1 *d/dτ* = *qd/dq*, and the *Eichler integrals B* and *C* compute to the following:   X *∞*X *q* *n* X*∞* *χ−*3(*n*)*q* *n* X*∞* *χ−*3(*n*)*q²* *n* *d−*1

| (−1) B =|=|− 2|
|---|---|---|
||2 2 n|2 2n|
|n=1 d|n ∞|n=1|n=1|

*χ−*3(*n/d*)*d²* *n n* (1 *− q*) *n* (1 *− q*)

X *qn*5*q²* 11*q⁴* 44*q⁵* = *χ−*3(*n*)*n* *−*2 *n* = *q −* + *q³ −* + +*...,* *n*=1 1 + *q* 4 16 25     X *∞*X *q* *n* 1 X *∞*X *q²* *n* *C* =  *χ−*3(*d*)*d²* 2 *−*  *χ−*3(*d*)*d²* 2 *n*=1 *d|n* *n* 4 *n*=1 *d|n* *n*

*∞* 3 5 1 X*n* 2*n* 2*q*424*q* = *χ−*3(*n*) 4Li₂(*q*) *−* Li₂(*q*) = *q − q* + + *q −* +*...* *n*=1

These formulas make it plain³⁸ that lim*q→*1*B* = 2 <u>1</u> *L*(2*,χ−*3) and lim*q→*1*C* = <u>1</u> 4 *ζ*(2). Moreover, by canceling modularity factors in the opposite weights 1 and *−*1 (the latter coming from basic properties [Wei77] of Eichler integrals), the forms *A*(*B −* <u>1</u> *L*(2*,χ*)) and *A*(*C −* <u>1</u> *ζ*(2)) have a weight zero symmetry around the Γ (6) cusp 2 *−*3 4 0 *τ* = 0. Expressing these two products in the Hauptmodul coordinate *x* leads to holonomic functions on *Y₀*(6) *∼*= P¹∖ *{*0*,*1*/*9*,*1*, ∞}* (see, for example, [KZ01, § 2.3]) which are overconvergent at *x* = 1*/*9, and such that the coefficients of the factors *AB* and *AC* in QJ*x*K give rise to simultaneous Ap´ery limits <u>1</u> 2 *L*(2*,χ−*3) and <u>1</u> 4 *ζ*(2) when compared to the coefficients of *A* (also considered as a function of *x*). This is Beukers’s framework [Beu87] for irrationality proofs. Our next lemma collects these remarks with indications on how to read them off from [Zag09].

Lemma 11.1.4. *Define power series HA*(*x*)*, HB*(*x*)*, and HC*(*x*) *in terms of the* *following formulas:*

<u>HB(x) HC(x)</u> *HA*(*x*) = *A*(*q*)*,* = *B*(*q*)*,* = *C*(*q*)*,* *HA*(*x*) *HA*(*x*)

*where x* = *x*(*q*) *is as in Equation11.1.2, so* X *HA*(*x*) = 1 + 3*x* + 15*x²* + 93*x³* +*...* = *anx* *n* *,*

23*x²* 145*x³* 3993*x⁴* X*n* *HB*(*x*) = *x* + + + +*...* = *bnx,* 4 4 16 2<u>343x³ 788x⁴</u> X *n* *HC*(*x*) = *x* + 6*x* + + +*...* = *cnx.* 9 3 *Then:*

*(1)The functions HA*(*x*)*, HB*(*x*)*, HC*(*x*) *are multivalued holonomic functions* *on* P¹∖ *{*0*,*1*/*9*,*1*, ∞}; that is, they extend to holomorphic functions on the* *universal cover.*
*(2)We have an∈* Z *and* [1*,*2*,...,n*]
2 *b* *n,*[1*,*2*,...,n*] 2 *c* *n∈* Z*.*

*(3)The radius of convergence of HA*(*x*)*, HB*(*x*)*, and HC*(*x*) *is R* = 1*/*9*. How-* *ever, any linear combination of the following two functions:*
<u>L(2,χ−3) ζ(2)</u> *HB*(*x*) *− HA*(*x*)*, HC*(*x*) *− HA*(*x*) 2 4 *has radius of convergence R* = 1*, where*

X *∞* *χ−*3(*n*) X *∞* 1 *π²* *L*(2*,χ−*3) = 2 *, ζ*(2) = 2 =*.* *n*=1 *n* *n*=1 *n* 6

*Proof.* This result follows from [Zag09, Table 3] and [Zag09, Table 5] (using an argument previously used by Beukers [Beu87]). To orient the reader, note that the sequence *an*is none other than Zagier’s sequence C from [Zag09]. Namely, there is an equality X *n* *n* 2 2*k* *an*=*,* *k k* *k*=0

|38We|have Li (1)|= ζ(2),|the Ces`aro|regularization|P χ|(n) := 1/3|out of the|
|---|---|---|---|---|---|---|---|
|average of the partial sums 1, 0, 0, 1, 0, 0, 1, 0, 0,... is the relevant interpretation in this context.||||||||
|This calculation and heuristic are readily made rigorous after an Abel summation.||||||||

2and *∞* *−*3 *n*=1

## and ansatisfies the recurrence

(*n* + 1) 2 *an*+1*− An*(*n* + 1)*an*+ *Bn²an−*1= *λan*(11.1.5)

for all *n* ([Zag09, Equation (3)]). Moreover, *bn*satisfies the same recurrence (11.1.5) for all *n ̸*= 0. In particular, the facts above concerning *HA*(*x*) and *HB*(*x*) are explained in §6 of [Zag09]. On the other hand, *cn*satisfies the recurrence

(*n* + 1) 2 *c* *n*+1*− An*(*n* + 1)*cn*+ *Bn²cn−*1= 1 + *λcn*(11.1.6)

for all *n ≥* 0. While this sequence is not explicitly in [Zag09], it is a disguised form of Zagier’s sequence A. More precisely, if one defines the functions

1 *x*2 3

|1 + x 1|· HA|x + 1 x|
|---|---|---|
|1 + x 1|· HB|x + 1 x|
|1 + x Using this, we deduce the following: for rational numbers a, b, and c. Let (x) +|· HC GA (x equation (11.1.5) except now for the values (that the first few coefficients are in agreement., namely, suppose that a + b · L bHB (x L (2 ,χ|x + 1) now satisfy the same recurrence for Suppose there exists a (2 ,χ) + cHC) − 3|
|(x) − x K ′′|2|HA with denominators of shape|
|x) y|+ (1 − 20 (2) were seen to be coming directly from the integral ZZ|x + 27 y n t (1|

*GA*(*x*) = = 1 + 2*x* + 10*x* + 56*x* +*...*

15*x²*3 *GB*(*x*) = = *x* + + 22*x* +*...* (11.1.7) 4

2208*x³* *GC*(*x*) = = *x* + 4*x* + +*...* 9

then the coefficients of) are exactly Zagier’s sequence A, that is, they satisfy *A,B,λ*) = (7*, −*8*,*2), and the coef- ficients of *GC*(*x n >* 0. This can be easily proved by showing that both functions satisfy the same ODE and then checking □

Proposition 11.1.8. Q*-linear relationship between* 1*, ζ*(2)*,* *and L*(2*,χ−*3)

*−*3)*/*2 + *c · ζ*(2)*/*4 = 0

## H(x) := aHA (x)

<u>ζ(2)</u> (11.1.9) = *b HB* (*x*) + *c HC*(*x*) *− HA*(*x*)*.* 4

*Then H*(*x*) *∈* QJ [1*,*2*,...,n*] 2 *, and H*(*x*) *satisfies* *the ODE* 2 *′*<u>c</u> *x*(1 *− x*)(1 *−* 9 *x*)*y* + 3(*−*1 + 3*x*)*y* = *b* + (11.1.10) 1 *− x*

*Proof.* The rationality claims were established above. Either from equation (11.1.5 and (11.1.6) or more directly using the definitions in terms of Eichler integrals following [Beu87], one verifies that = *H*(*x*) satisfies the given differential equation. □

Remark 11.1.11. In [Beu79], Beukers gave alternate proofs of the irrationality of *ζ*(2) and *ζ*(3) in terms of multiple integrals. For example, Ap´ery’s approximations to *ζ* *n n n* <u>− t) s (1 − s)</u> 2 (1 *− st*) *n*+1 *dsdt,* (11.1.12) [0*,*1]

when evaluated as *an− bnζ*(2). We note that the approximations to *L*(2*,χ−*3) and *ζ*(2) considered here (and in [Zag09]) can also be viewed in the same way. In particular, one can easily verify (either by hand using a little effort or by us- ing [AZ90] without any effort) the identities:

X *∞*ZZ 9 *n* *s* *n* *t* *n* (1 *− s³*) *n* (1 *− t³*) *n* *L*(2*,χ−*3)*HA*(*x*) *−* 2*HB*(*x*) = *x* *n* 2 2 2*n*+1 *dsdt,* *n*=0 [0*,*1] 2 (1 + *st* + *s t*) (11.1.13) and

X *∞*ZZ <u>(1 − s²)</u> *n* <u>(1 − t²)</u> *n* *ζ*(2)*GA*(*x*) *−* 4*GC*(*x*) = *x* *n* (*−*1) *n* *n*+1 *dsdt.* (11.1.14) *n*=0 [0*,*1] 2 (1 *− st*)

One easily finds that

<u>9st(1 − s³)(1 − t³) (1 − s²)(1 − t²)</u> max 2 2 2 2 = 1*,* max 2 = 1*,* (11.1.15) [0*,*1] (1 + *st* + *s t*) [0*,*1] 1 *− st*

the maxima being obtained at *s* = *t* = 1*/*2 in the first case and *s* = *t* = 0 in the second. It follows that the integrals are all bounded by 1 which gives a transparent proof that the functions *H*(*x*) considered in Proposition11.1.8overconverge beyond the singularity at *x* = 1*/*9 to the entire unit disc. We can also evaluate the geometric series to express the integral formula (11.1.13) as ZZ

||2 2|
|---|---|
|2 2 2|3|

1 + *st* + *s t* *L*(2*,χ−*3)*HA*(*x*) *−* 2*HB*(*x*) = 3 *dsdt.* [0*,*1]2 (1 + *st* + *s t*) *−* 9*st*(1 *− t*)(1 *− s*)*x* (11.1.16) By (11.1.15), this formula represents the function *L*(2*,χ−*3)*HA*(*x*) *−* 2*HB*(*x*) as a continuous integral of a family of (rational, as it happens) functions *fs,t*(*x*) *∈* *O*(C ∖ [1*, ∞*)) *holomorphic* on C ∖ [1*, ∞*). The property of being a holomorphic function over a complex domain is inherited by any continuous integration over a parameter (*s,t*) *∈* [0*,*1] 2, and so the integral representation makes equally trans- parent the analyticity of (11.1.16) on C ∖ [1*, ∞*). This is Zudilin’s point of view in [Zud17]. *△*

Remark 11.1.17. These integral representations, and especially (11.1.16), may also be compared to Zudilin’s [Zud03,Riv06,Nes16] ZZ <u>dsdt</u> *L*(2*,χ−*4)*U* (*x*) *− V* (*x*) := p [0*,*1]2(*s − s²*)(*t − t²*) *·* 1 *− st −* (*s − s²*)(*t − t²*)*x* X *∞*ZZ (*s − s²*) *n−*1*/*2 (*t − t²*) *n−*1*/*2 = *− x* *n* *n*+1 *dsdt* *n*=0 [0*,*1] 2 (1 *− st*)

giving rational approximants to Catalan’s constant *G* = *L*(2*,χ−*4). In this instance, the integrand peak rate is

2 2 *√*!*−*5 <u>(s − s)(t − t) 1 + 5</u> max 2 =*,* [0*,*1] 1 *− st*

*√* 5 and indeed the singularities of the linear ODE are at 0*,* <u>1±</u> 2 <u>5</u>, and *∞*: precisely the same as for Ap´ery’s approximants to *ζ*(2). Unfortunately, due to the half- integral exponents in this integral representation, the denominators in these rational approximations are as big as 16 *n* [1*,...,*2*n*] 2. A different holonomic sequence of rational approximants to *G* was given by case E in [Zag09], where the ODE singularities are *{*0*,*1*/*8; 1*/*4*, ∞}* (the first two of which are overconvergent), and the denominator types are [1*,...,n*] 2. *√* 5 Since *e² >* 16*·*(1*/*4) and *e⁴ >* <u>1+</u> 2 <u>5</u> (by a wide margin!), this definitely pre- cludes an approach to the irrationality of the Catalan constant by our method using either of these particular families of rational approximants, unless some completely new idea is discovered. *△*

11.2. The symmetrization of *H*(*x*). Let *a*, *b*, and *c* be complex numbers such that
*a* + *b · L*(2*,χ−*3)*/*2 + *c · ζ*(2)*/*4 = 0*.* Then we may define *H*(*x*) *∈* CJ*x*K as in equation (11.1.9). If we additionally assume that 1, *π²*, and *L*(2*,χ−*3) are linearly dependent over Q, then we can choose *a*, *b*, and *c* to be rational, although the arguments of this section will not require this hypothesis. We now let *G*(*y*) be the symmetrization of *H*(*x*):

Definition 11.2.1. Let *G*(*y*) = Sym + *H*(*x*) as defined in equation (9.0.9), so

<u>x</u> *G*(*y*) = *H*(*x*) + *H ∈* CJ*y*K*,* *x −* 1

and let *GA*(*x*) = Sym + *HA*(*x*), so

<u>x</u> *GA*(*y*) = *HA*(*x*) + *HA ∈* ZJ*y*K*.* *x −* 1

Note that *GA*(*y*) = 2*−*27*y*+ 1014*y²−*49536*y³*+*...*; the function *GA*(*y*) satisfies an order 4 ODE X3

(*i*)
*c* *i*

(*y*)*GA* (*y*) = 0
*i*=0 which we give explicitly later in equation (12.1.5). The span of *GA*(*y*) and its derivatives generates, over Q(*x*), the space spanned by *HA*(*x*) and *HA*(*x/*(*x −* 1)) and their derivatives (which are both vector spaces of dimension 4). By Lemma9.0.3

(2), we immediately have the following: Lemma 11.2.2. *If a,b,c ∈* Q*, then G*(*y*) *has denominator type* [1*,*2*,...,*2*n*]
2 *.*

12. Functional Linear Independence
Let *Ai*(*x*) *∈* QJ*x*K be a collection of holomorphic functions functions on P¹ ∖ *S* for some finite set *S*. (In our situation, they will all be Siegel *G*-functions.) Suppose we wish to prove that the *Ai*(*x*) are linearly independent over Q(*x*) or C(*x*). One strategy is as follows. Let *γ* be a path in C; for example, take a path starting at *x* = 0, avoiding other points in *S*, and then returning to 0. The functions *Ai*(*x*) can be analytically continued along *γ*, and as we return to *x* = 0 we obtain a sequence of functions *A*b*i*(*x*) which may now have singularities at *x* = 0. Certainly

any polynomial relationship between the *Ai*(*x*) extends to (the same) polynomial relationship between the *A*b*i*(*x*), and hence also to a polynomial relationship between the *A*b*i*(*x*)*−Ai*(*x*), which can sometimes be useful. But we can alternatively consider any identity between the *A*b*i*(*x*) *modulo* functions which are holomorphic at 0. What may (and often does) happen in principle is that this reduces a linear relationship between a large number of functions to a smaller number of functions, and one can hope to employ some form of inductive strategy to establish full linear independence. A typical example is as follows: Suppose that the path *γ* starts at 0 *∈ S* and is a simple loop around a single point 1 *∈ S*. Then, if a proper subset of the functions *Ai*(*x*) are actually holomorphic at *x* = 1, the corresponding *A*b*i*(*x*) vanish modulo holomorphic functions, and we obtain a corresponding linear relationship between the *A*b*i*(*x*) with fewer terms. A basic example of this is as follows. Suppose that *A₁*(*x*) = 1*, A₂*(*x*) = log(1 *− x*)*, A₃*(*x*) = Li₂(*x*)*.*

After a suitably oriented loop around zero, we have

*A* b₁(*x*) = 1*, A*b₂(*x*) = log(1 *− x*) + 2*πi, A*b₃(*x*) = Li₂(*x*) + 2*πi*log(*x*)*.*

Now, modulo holomorphic functions at zero, we obtain a linear relationship between the three functions 0, 0, and 2*πi*log(*x*). Clearly this forces the coefficient of *A*b₃(*x*) to be zero, and reduces us to showing that *A₁*(*x*) and *A₂*(*x*) are linearly independent because log(1 *− x*) is not a rational function. We will use this strategy a number of times below. Note that another argument in this case would be to consider the functions *A*b*i*(*x*)*− Ai*(*x*) which reduces the problem to the C(*x*)-linear independence of 1 and log*x*.

Lemma 12.0.1. *The seven functions Bi*(*y*) *for i* = 1*,...,*7 *defined in Section10* *in equations (10.1.2), (10.1.3), and (10.2.1) respectively are linearly independent* *over* C(*y*)*.*

*Proof.* We first of all note that the *Bi*(*y*) are all elements of QJ*y*K. Therefore any linear dependency over C(*y*) upgrades to one over Q(*y*), and so it suffices to prove the result over Q(*y*). We begin by proving the linear independence of the *Bi*(*y*) for *i* = 1*,...,*5. By Lemma9.0.3, it suffices to prove the linear independence of the 5-functions 1, log(1 *− x*), log²(1 *− x*), Li₂(*x*), and and *J*(*x*) of equation (10.1.5) over Q(*x*). Cer- tainly 1, log(1 *− x*), and log²(1 *− x*) are independent since log(1 *− x*) is transcen- dental over Q(*x*). These three functions are also defined on P¹ ∖ *{*1*, ∞}* which distinguishes then from Li₂(*x*) — take a path *γ* from 0 which winds around *x* = 1, then winds around *x* = 0, then winds (in the opposite way) around *x* = 1, and returns to zero (as in Figure12.0.7). The first three functions will be invariant, but Li₂(*x*) has non-trivial monodromy on this path. So Li₂(*x*) is independent of these previous functions. Now suppose that *J*(*x*) was a Q(*x*)-linear combi- nation of 1*,*log(1 *− x*)*,*log²(1 *− x*)*,*Li₂(*x*). If the coefficient of Li₂(*x*) was non- trivial, then, after scaling, we may assume that it is 1. But now by differenti- ation, and using the ODE10.1.6for *J*(*x*), we obtain a new relation over Q(*x*) with 1*,*log(1 *− x*)*,*log²(1 *− x*), and *J*(*x*) only (with a non-trivial coefficient of *J*(*x*) because of the ODE). But *J*(*x*) also has non-trivial monodromy over the path *γ*, so we conclude as for Li₂(*x*) above. Now let us return to the P¹ ∖ *{*0*,*4*, ∞}* domain

and consider the functions *B₆*(*y*) and *B₇*(*y*). Recall that: Z Z <u>B₃(y) B₄(y)</u> *B₆*(*y*) = *dy, B₇*(*y*) = *dy.* *y y*

Using the derivation formula Z Z <u>d</u>*′* *A*(*y*) *F* (*y*)*dy* = *A* (*y*) *F* (*y*)*dy* + *A*(*y*)*F* (*y*)*,* (12.0.2) *dy*

we can firstly assume that the coefficients of our linear relation in Q(*y*) are poly- nomials, and then by differentiation reduce to an equality of the form Z Z X5 <u>B₃(y) B₄(y)</u> *a₀ dy* + *a₁ dy* = *bi*(*y*)*Bi*(*y*)*,* (12.0.3) *y y* *i*=1

where now *a₀* and *a₁* are constants which are not both zero and *bi*(*y*) *∈* Q(*y*). We note the *d*2 *y*(4 *− y*) *B₂*(*y*) = (2 *− y*)*B₂*(*y*) + *y,* *dy* *d* *y*(4 *− y*) *B₃*(*y*) = *− B₂*(*y*) + 2*y,* *dy* (12.0.4) *d* *y*(4 *− y*) *B₄*(*y*) = (2 *− y*)*B₄*(*y*) + (4 *− y*)*B₂*(*y*) *−* 2*y*(4 *− y*)*,* *dy* *d* 2*y*(4 *− y*) *B₅*(*y*) = (4 *− y*)*B₅*(*y*) *−* 2*B₂*(*y*) + 4*y*)*,* *dy*

But now let us differentiate (12.0.3) to get

X5 <u>B₃(y) B₄(y)</u>*′i* *a₀* + *a₁* = *bi*(*y*)*Bi′*(*y*) + *b* (*y*)*Bi*(*y*)*.* (12.0.5) *y y* *i*=1

We see from equation (12.0.4) and equating the coefficients of *B₄*(*y*) and *B₃*(*y*) respectively (and using the linear independence of *Bi*(*y*) for *i* = 1*,...,*5 that <u>a₀</u>*′* = *b₃*(*y*)*,* *y* (12.0.6) <u>a₁</u>*′*<u>(2 − y)</u> = *b₄*(*y*) + *b₄*(*y*)*.* *y y*(4 *− y*)

From the former equation we get (up to constant)

*b₃*(*y*) = *a₀* log(*y*)*,*

which, since *b₃*(*y*) *∈* Q(*y*), can only happen if *a₀* = 0. We may also write the latter equation as p <u>a₁ y(4 − y) d</u> p = *b₃*(*y*) *y*(4 *− y*) *y dy* But the integral of the left-hand side is not algebraic (if *a₁ ̸*= 0) but the integral of the right-hand side is, so once more this can only happen when *a₁* = 0, and the linear independence is established. □

*δ β*

## 0 α 1

Figure 12.0.7. The path *γ* = *α*

*−*1 *β* *−*1 *δβα*

12.1. Linear Independence of pure functions and Zagier functions. Recall from Definition11.2.1that
<u>x</u> *G*(*x*) = *H*(*x*) + *H.* *x −* 1

We also let <u>x</u> *GA*(*x*) = *HA*(*x*) + *HA ∈* ZJ*x*K*,* *x −* 1 which is a homogenous solution to a degree 4 ODE (given explicitly in equa- tion (12.1.5) below). Our final functional linear independence result is as follows:

Lemma 12.1.1 (14 functions). *The seven functions* Z Z Z *′* <u>G(y) − G(0) G(y) − G(0) − G (0)y</u> *G*(*y*)*dy, dy,* 2 *dy,* *y y* *G*(*y*)*,G* *′*

(*y*)*,G* *′′*
(*y*)*,G* *′′′*
(*y*)*,*
*together with the seven functions Bi*(*y*) *for i* = 1*,...,*7*, are linearly independent* *over* C(*y*)*.*

Remark 12.1.2. It is easy enough to discover Lemma12.1.1experimentally. A collection of power series *Ai*(*x*) which satisfy a linear relation over C(*y*) also satisfy a linear relation with coefficients in C[*y*], and thus with coefficients which are polynomials of degree *≤ D* for some *D ∈* N*>*0. But the question as to whether there exists such a relation for any given *D* is equivalent to the vanishing of the determinant of an explicitly computable matrix. Once one establishes that there are no such linear relations for *D* of moderate size (say *D* = 20), one is sufficiently convinced the result is true and then one writes down a proof. We admit that this is how we arrived at both Lemma12.1.1and Lemma14.3.1, even though there is most likely a higher level proof which better explains the precise numerology. See also Remark12.1.12. *△*

*Proof.* Since the *Bi*(*y*) are linearly independent by Lemma12.0.1, any dependence must include at least one of the terms above with a non-zero coefficient. Let *γ* denote a path which first traverses 4, then *−*1*/*72, then 4 in the opposite direction, and then back to 0. The function *G*(*y*) is replaced by *G*b(*y*), which is a solution to the same non-homogenous differential equation at *G*(*y*). On the other hand,

the functions *B*b*n*(*y*) = *Bn*(*y*) remain invariant Since *G*(*y*) *̸*= *G*b(*y*), we obtain an equivalent relation between the functions Z Z <u>b</u> Z <u>b</u>*′* *G* b(*y*)*dy, dy,* 2 *dy,* <u>G(y) − G(0) G(y) − G(0) − G (0)y</u> *y y*

*G* b(*y*)*, G*b*′*(*y*)*, G*b*′′*(*y*)*, G*b*′′′*(*y*)

and the *Bi*(*y*) with the same coefficients. Hence, with ∆ = *G*b(*y*)*− G*(*y*), we obtain a non-zero C(*y*)-linear relationship between the seven functions Z Z Z <u>∆(y) ∆(y)</u>*′ ′′ ′′′* ∆(*y*)*dy, dy,* 2 *dy,* ∆(*y*)*,* ∆ (*y*)*,* ∆ (*y*)*,* ∆ (*y*) *y y*

But ∆(*y*) is now a homogenous solution to the corresponding degree 4 ODE which is irreducible, and so by replacing ∆(*y*) by its translates under elements of the monodromy group *π₁*(P¹ ∖ *{*0*, −*1*/*72*,*4*, ∞}*), we deduce that the corresponding linear relation must hold for any such ∆(*y*), including in particular the holomorphic solution ∆(*y*) = *GA*(*y*). Assume such a linear relation exists. After scaling, we may assume that the coefficients lie in C(*y*) Using (12.0.2) again: Z Z <u>d</u>*′* *A*(*y*) *F* (*y*)*dy* = *A* (*y*) *F* (*y*)*dy* + *A*(*y*)*F* (*y*)*,* (12.1.3) *dy*

after repeated differentiation we may assume that the coefficients of the three in- tegral terms are all constants, and that at least one is non-zero. Hence there exists a relation Z Z Z X3 <u>GA(y) GA(y)</u>(*i*) *a₀ GA*(*y*)*dy* + *a−*1*dy* + *a−*2 2 *dy* = *bi*(*y*)*GA* (*y*)*.* (12.1.4) *y y* *i*=0

Note that we cannot insist that the *bi*(*y*) *∈* C[*y*], for two reasons. First is that the derivative terms from the integrals involve *GA*(*y*) divided by powers of *y*. But also

(3) (4)
when differentiating *GA* (*y*) we obtain *GA* (*y*), and to write this in terms of lower

(*i*)
order derivatives in *GA* (*y*) we need to divide by the leading term in the differential equation. In fact, *GA*(*x*) satisfies the ODE

X4

(*i*)
*c* *i*

(*y*)*GA* (*y*) = 0*,*
*i*=0

## where ci(y) are defined as follows:

*c₀*(*y*) = *−* 18(3 + 126*y −* 712*y²* + 360*y³*)*,*

*c₁*(*y*) = 2(*−*2 *−* 2761*y* + 141632*y² −* 280328*y³* + 176412*y⁴ −* 95616*y⁵* + 20736*y⁶*)*,*

*c₂*(*y*) = 2*y*(*−*34 *−* 6353*y* + 690355*y² −* 1065613*y³* + 867876*y⁴ −* 438336*y⁵* + 72576*y⁶*)*,*

*c₃*(*y*) = 2(*−*4 + *y*)*y²*(10 + 204*y −* 118195*y²* + 146946*y³ −* 142848*y⁴* + 41472*y⁵*)*,*

*c₄*(*y*) = (*−*4 + *y*) 2 *y³*(1 + 72*y*)(*−*1 + 118*y −* 122*y²* + 144*y³*)*.* (12.1.5)

Thus we can assume that *bi*(*y*) *∈* C[*y,c₄*(*y*) *−*1]. Differentiating equation (12.1.4) one more time gives an identity

X3 <u>GA(y) GA(y)</u>*′i* (*i*) (*i*+1) *a₀GA*(*y*) + *a−*1+ *a−*2 2 = *b* (*y*)*GA* (*y*) + *bi*(*y*)*GA* (*y*)*.* (12.1.6) *y y* *i*=0 We rewrite (12.1.6) as

<u>GA(y) GA(y)</u> *aGA*(*y*) + *b* + *c* 2

||y|y||
|---|---|---|---|
|3||3||
|′i|(i)|i−1|(i)|
|i=0||i=1||
|3||3||
|′i|(i)|i−1|(i)|
|i=0||i=1||

X X = *b* (*y*)*GA* (*y*) + *b* (*y*)*GA* (*y*) + *b₃*(*y*)*G*

(4)
(*y*)*,*
(12.1.7)

X X X3<u>c</u> <u>i</u>

<u>(y)</u>
= *b* (*y*)*GA* (*y*) + *b* (*y*)*GA* (*y*) *− b₃*(*y*)*G*

(*i*)
(*y*)*,*
*i*=0 *c₄*(*y*)

and thus we deduce the simultaneous equations

*′*<u>c₃(y)</u> *b₃*(*y*) + *b₂*(*y*) *− b₃*(*y*) = 0*,* *c₄*(*y*)

*′*<u>c₂(y)</u> *b₂*(*y*) + *b₁*(*y*) *− b₃*(*y*) = 0*,* *c₄*(*y*) (12.1.8) *′*<u>c₁(y)</u> *b₁*(*y*) + *b₀*(*y*) *− b₃*(*y*) = 0*,* *c₄*(*y*)

*′c₀*(*y*) *a−*1*a−*2 *b₀*(*y*) *− b₃*(*y*) = *a₀* + + 2 *,* *c₄*(*y*) *y y*

Recall that *b₃*(*y*) *∈* C[*y,c₄*(*y*) *−*1]. Moreover, given *b₃*(*y*), one can inductively solve for *bi*for *i ∈{*2*,*1*,*0*}* from the equation

<u>c</u> <u>i+1(y)</u>*′i* *b* *i*

(*y*) = *b₃*(*y*) *− b*+1(*y*)*.* *c₄*(*y*)
Our strategy is as follows. Since *b₃*(*y*) *∈* C(*y*), we can consider the power series expansion of *b₃*(*y*) around *∞* and around any point *α ∈* C. Then, by considering the final equation, we obtain an explicit bound on the order of any pole of *b₃*(*y*) at *α* (note that *b₃*(*y*) will be holomorphic unless *α* = *∞* or is a root of *c₄*(*y*)). But that confines *b₃*(*y*) to be a rational function such that divisor (*b₃*(*y*)) + *D ≥* 0 for an explicit divisor *D* supported at the roots of *c₄*(*y*). This is a finite dimensional (explicitly computable) vector space, and then we can solve for all possible *b₃*(*y*) using linear algebra. Another way to view this is to think of this system as a (non- homogenous) ODE in *b₃*(*y*), and we are computing the (possible) local expansions around any point using the Frobenius method. Explicitly, with *α ̸*= *∞*, and

X *∞* *b₃*(*y*) = *ri*(*y − α*) *i* *,* *i*=*N* (with *N* = *Nα*and *ri−* = *ri,α*, and suppressing the subscript below) then:

(1)If *α* = 0, the last equality becomes:
*a−*1*a−*2*−*12 2 *N −*4 *a₀* + + 2 = (3 *− N*) (5 *−* 2*N*) *rNy* +*...* *y y*

(2)If *α* = 4, the last equality becomes: *a−*1*a−*2*−*1*N −*4 *a₀* + +
2 = (3 *− N*)(2 *− N*)(5 *−* 2*N*)(3 *−* 2*N*)*rN*(*y −* 4) +*...* *y y* 4

(3)If *α* = *−*1*/*72, the last equality becomes: <u>a−1a−2</u> 2 *N −*4 *a₀* + +
2 = (3 *− N*) (2 *− N*)(1 *− N*)*rN*(*y* + 1*/*72) +*...* *y y*

(4)If *α* is a root *β* of 144*y³ −* 122*y²* + 118*y −* 1 = 0, then <u>a−1a−2</u> *N −*4 *a₀* + +
2 = (3 *− N*)(2 *− N*)(1 *− N*)(1 + *N*)*rN*(*y − β*) +*...* *y y*

(5)At *α →∞*, with
X *∞* *b₃*(*y*) = *y* *N* *r* *i* *y* *−i* *,* *i*=*N* we have *a−*1*a−*2*−*12 2 *N −*4 *a₀* + + 2 = (3 *− N*) (5 *−* 2*N*) *rNy* +*...* *y y* 4

From this we deduce that: *N₀ ≥* 2 *N₄ ≥* 2 *N−*1*/*72*≥* 1 (12.1.9) *Nβ≥ −* 1 *N∞≤* 4*.*

From this, it follows that

<u>y²(y − 4)</u> 2 <u>(y + 1/72)</u> *b₃*(*y*) = 3 2 *Q*(*y*)*,* (12.1.10) (144*y −* 122*y* + 118*y −* 1)

where *Q*(*y*) is a polynomial of degree at most 2. However, if we write

*Q*(*y*) = *q₀* + *q₁y* + *q₂y²,*

then we find that *a−*1*a−*252542464*y¹²q₂* +*...* *a₀* + + 2 = 2 2 3 4 (12.1.11) *y y* 36*y* (*−*1 + 118*y −* 122*y* + 144*y*)

where the numerator on the right-hand side is a degree 12 polynomial with coeffi- cients linear in Z*q₀ ⊕* Z*q₁ ⊕* Z*q₂*. But now by linear algebra one can directly check that there are no choices of the parameters *qi*to even make the numerator vanish to order (at least) one at a non-zero root of the denominator. Hence no such *b₃*(*y*) exists, and we are done. □

Remark 12.1.12. Suppose instead we had tried to prove the (false!) linear inde- pendence of the seven functions *Bi*(*y*) together with Z Z Z *′* <u>G(y) − G(0) G(y) − G(0) − G (0)y</u> *G*(*y*)*dy, dy,* 2 *dy,* *y y* Z *′ ′′* 2 <u>G(y) − G(0) − G (0)y − G (0)y</u>*′ ′′ ′′′* 3 *,dy,G*(*y*)*,G* (*y*)*,G* (*y*)*,G* (*y*)*,* *y*

that is, adding another integral. Then the argument would have proceeded exactly as above except now we could only deduce that *N₀ ≥* 1 rather than *N₀ ≥* 2. Then, writing <u>q</u> <u>−1</u> 2 *Q*(*y*) = + *q₀* + *q₁y* + *q₂y,* *y* just as in equation (12.1.11), we would have found that

*a−*1*a−*2*a−*352542464*y¹³q₂* +*...* *a₀* + + 2 + 3 = 3 2 3 4 *y y y* 36*y* (*−*1 + 118*y −* 122*y* + 144*y*)

There is now a unique choice of the parameters *qi*up to scalar which allows us to remove a single factor of the numerator, namely (up to scalar)

<u>1</u>2 *Q*(*y*) = *−* 278 *−* 844*y −* 4644*y.* *y*

With this choice of *b₃*(*y*) as coming from equation (12.1.10), the powers of (144*y³−* 122*y²* + 118*y −* 1) disappear completely, and we arrive at the equality

*a−*1*a−*2*a−*3676 2 *a₀* + + 2 + 3 = 2 + 3 *.* *y y y* 9*y y*

This, of course, does now have solutions. This reflects that there *is* a linear depen- dence between these functions. In fact, there is already a C(*y*)-linear dependence between the functions Z Z <u>GA(y) GA(y)</u>*′ ′′ ′′′* 2 *dy,* 3 *dy, GA*(*y*)*, GA*(*y*)*, GA*(*y*)*, GA*(*y*)*,* and 1*.* *y y*

Note as another consistency check with the solution *a−*2= 676*/*9 and *a−*3= 2, we have (in analogy with equation12.1.6) that

*GA*(*y*) *GA*(*y*) *GA*(*y*) 676 *GA*(*y*) *GA*(*y*) *a₀GA*(*y*) + *a−*1+ *a−*2 2 + *a−*3 3 = 2 + 2 3 *y y y* 9 *y y* 4 866 68728 = 3 + 2 *−* +*...* *y* 9*y* 3

with no 1*/y* term, consistent with it being a derivative of a meromorphic function at *y* = 0. *△*

13. Proof of the linear independence of 1*,ζ*(2), and *L*(2*,χ−*3)
In this section, we complete the proof of TheoremAusing the results of Appen- dixA. The argument is by a contradiction, by proving that a certain *G*-function cannot exist. Suppose for the contradiction that there exists a Q-linear relation among the periods 1*,ζ*(2)*,L*(2*,χ−*3), which we could write as

*a* + *b · L*(2*,χ−*3)*/*2 + *c · ζ*(2)*/*4 = 0 (13.0.1)

with some rational integers *a,b,c ∈* Z, not all zero. Proposition11.1.8then con- structs a certain *G*-function *H*(*x*) *∈* QJ*x*K with denominator type [1*,...,n*] 2 and continuing holonomically on P¹ ∖ *{*0*,*1*/*9*,*1*, ∞}*. Now § 11.2converts the *G*-function *H*(*x*) to a *G*-function *G*(*y*) := Sym + *H*(*x*) *∈* QJ*y*K in the symmetrization coordinate

*y* := *x* + *x/*(*x −* 1) = *x²/*(*x −* 1)*.*

Lemma11.2.2shows that the denominator type of *G*(*y*) *∈* QJ*y*K is [1*,...,*2*n*] 2. On the other hand, *G*(*y*) is holonomic on *y ∈* P¹ ∖ *{*0*,*4*, ∞, −*1*/*72*}*, holomorphic on *y ∈* C ∖ [4*, ∞*), and with Z*/*2 local monodromy around *y* = 4. We apply Theorem6.0.2with the 14 *×* 2 denominators type array

t 0 2 2 2 2 2 2 2 2 2 2 2 2 2 b := (13.0.2) 0 0 0 2 2 2 2 2 2 2 2 2 2 2

## and the integrations vector

e := (0*,*0*,*1; 0*,*0*,*0*,*0*,*0*,*0; 1*,*1*,*1*,*1*,*1)*,*

taking over in (6.0.9) after replacing the letter *x* there by the symmetrization letter

*y* := *x* + *x/*(*x −* 1) = *x²/*(*x −* 1);

and taking the following ordered list of functions *{fi}* 14 *i*=1, see (10.1.2), (10.1.4), and (10.2.1):

*B₁*(*y*)*, B₂*(*y*)*, B₃*(*y*); *B₄*(*y*)*, B₅*(*y*)*, G*(*y*)*, G* *′*

(*y*)*, G* *′′*
(*y*)*, G* *′′′*
(*y*)*,*
Z Z Z *′* <u>G(y) − G(0) G(y) − G(0) − G (0)y</u> *B₆*(*y*)*, B₇*(*y*)*, G*(*y*)*dy, dy,* 2 *dy.* *y y*

The Q(*y*)-linear independence of these 14 functions was proved in Lemma12.1.1. The denominator types were computed in Lemma10.2.2. For the integrals, we note that the shift in indexing caused by dividing by powers of *y* means that these functions are not literally of denominator type *n*[1*,*2*,...,*2*n*] 2 but rather of type *n*[1*,*2*,...,*2*n* + 3] 2; this is not an issue by Remark6.0.12. Let us denote by *HY₀*(2)the 14-dimensional Q(*y*)-linear span of these functions. For the analytic maps *φ* figuring in the various holonomy bounds we have developed, we take restrictions *φ*(*rz*) of the holomorphic mapping *φ ∈O*(D) of LemmaA.4.4. From Corollary9.0.19used with Σ⁰ *Y* 0

(2) := *{−*1*/*72*}*, Σ¹
*Y* 0

(2) := *∅*, *φY*0(2):= *φ*,
and *UY₀*(2)a sufficiently small open neighborhood of the line segment [*−*1*/*72*,*0], we have the analyticity *φ* *∗* *HY₀*(2)*⊂M*(D).

Figure 13.0.3. The *ξ ∈* [1*.*325*,*3] fragment of the graph of (6*ξ* +

*I* *ξ* 14

(*ξ*))*/*98, displaying the interval *ξ ∈* [2*,*13*/*6] as the identical
minimizer.

## For the denominator rates, we calculate

*♭*<u>1 · 0 + (3 + 5) · 2 + (7 + 9 + 11 + 13 +... + 27) · 4 191</u> *τ* (b) = 2 = (13.0.4) 14 49 and, from Figure13.0.3which reveals *ξ ∈* [2*,*13*/*6] to be the identical minimizer, ( *m* ) *♯*<u>2</u> X *τ* (e) = 2 min *ξ ei*+ max *eiIξm*(*ξ*) *m ξ∈*[0*,m*] *i*=1 1*≤i≤m* () (13.0.5) 6*ξ* + *Iξ* 14

(*ξ*) 12 + *I₂*14(2) 27
= min = =*.* *ξ∈*[0*,*14] 98 98 80

We obtain *♭ ♯*191 27 16603 *τ*(b; e) = *τ* (b) + *τ* (e) = + = = 4*.*235459*...,* (13.0.6) 49 80 3920 arriving at the number 191 49 + 27 80 = 16603 3920 in (A.5.1). We can now connect to our holonomy bounds to prove TheoremA. By Proposi- tion11.1.8and Lemma12.1.1, we have a set of *m* = 14 (holonomic) functions lin- early independent over Q(*y*) that are in QJ*y*K with the denominator types (13.0.2), contingent upon the Q-linear dependency (13.0.1). Hence it suffices to prove that (any one of) our holonomy bounds yields *m <* 14: this will refute (13.0.1). For example:

*Proof via Theorem7.0.1.* Applying Theorem7.0.1, we obtain the upper bound *m ≤*

13*.*9938*...*, as computed in (A.5.1). □ *Proof via Theorem6.0.2.* Apply Theorem6.0.2with *l* = 1*,r₀* = *e*
*−*1*/*2 *,γ₁* = 14 *·*

0*.*209 = 2*.*926; we pick this particular parameter based on the numerics in Exam- ple7.6.8. In this case, we have
Z1 2*t · gφ,γ* *∗*

(*t*)*dt* = 11*.*316*,...*
0 and thus the holonomy bound reads <u>1</u>2<u>1</u>

11*.*316*...* + *·* 2*.*926 *·*
<u>14 2</u> *m ≤* = 13*.*730*... <* 14*.* 5448339453535586608000000000 27 191 log 256 *· −* + 8658833407565631122430056127 80 49 □

*Proof via Theorem7.1.6.* With the choice of parameters as in Example7.4.6with *r₀* = *e* *−*1*/*2 and *r₁* = 1, we obtain the bound (see equation7.4.7)

## m ≤ 13.7206... < 14. □

Of course we may also apply other holonomicity bounds in § 7. See Example7.4.6 with four parameters *ri*rather than two, and Examples7.5.9and7.6.8.

Remark 13.0.7. Had we stayed in the cruder framework e = 0 of Theorem2.5.1 without added integrals, we would have had to augment b to the array  t 0 2 2 2 2 2 2 2 2 2 2 2 2 2 b *′* :=  0 0 0 2 2 2 2 2 2 2 2 2 2 2 *.*

Note that although this b *′* is not of the particular form in Theorem6.0.2, we could apply the more general denominator formula (8.0.2) in Theorem8.0.1. However, for the sake of simplicity, we give a good enough estimate of *τ* *♭♭* (b *′* ) which is sufficient to illustrate the necessity of working with nonzero e. On one hand, the upper bound argument in Remark8.0.6applies to those b *′* such that every column in b *′*

has two values including one of which is 0. Therefore we have *τ* *♭♭* (b *′* ) *≤* (2 + 2 +

1) *−* 14 <u>1</u> 2(1 2
*·* 2 + 3 2 *·* 2 + 8 2 *·* 1) = <u>32</u> 7
= 4*.*571*...*.
On the other hand, by the definition of (8.0.2), we have an easy lower bound by only considering n satisfying that *nj*1*> nj*2implies *ij*1*≥ ij*2and then we have *τ* *♭♭* (b *′* ) is at least <u>1 · 0 + 3 · 2 + 5 · (2 + 1) + (7 + 9 +... + 17) · (2 + 2) + (19 + 21 + 23 + 25 + 27) · (2 + 2 + 1)</u> 142 <u>884</u> = = 4*.*510*... ,* 196 a significantly worse value than (13.0.6). *△*

14. Products of two logarithms
In this section, we apply our methods to certain products of logarithms. Baker’s theorem [Bak22] gives a definitive result for linear forms in logarithms, even over Q, but we still do not know how to show that log 2*·*log 3 or *π ·*log 2 is irrational. While our methods cannot (as yet!) handle those cases either, we do prove TheoremC, which we recall again here: <u>m 1</u> Theorem 14.0.1. *Let m,n ∈* Z ∖ *{−*1*,*0*} be integers such that −* 1 *<* 6 *.* *n* 10 *Then* <u>1 1</u> log 1 + log 1 + (14.0.2) *m n* *is irrational. Moreover, for m ̸*= *n, the following are linearly independent over* Q*:* 1 1 1 1 1*,* log 1 +*,* log 1 +*,* log 1 + log 1 +*.* (14.0.3) *m n m n*

Remark 14.0.4. We could certainly improve the constant 10 *−*6 by our meth- ods, but some computation suggests that it is unlikely one could do better than (say) 10 *−*4, and most likely not even that far; we make this choice of constant for its relative simplicity. *△*

The degenerate case of *m* = *n* is a trivial consequence of the transcendence of log*r* for *r >* 0 in Q ∖ *{*1*}*, and so we shall assume that *m ̸*= *n*. We begin by recalling a proof of the irrationality of <u>1</u> log 1 + (14.0.5) *m*

for *m ≥* 1 from [AR79,AR80,Chu79,vdP79,vdP80]), based on the method of Ap´ery limits. It is closely related to the construction we recounted in Basic Re- mark2.10.1, and also to the Hermite–Pad´e construction in § 3.3.7for the logarithm function. Let *a >* 1 be an integer. The function X *∞* <u>1</u>*n* *A*(*a,x*) := *√* = *un*(*a*)*x* (14.0.6) 1 *−* 2*ax* + *x²* *n*=0

lies in ZJ*x*K if *a* is odd and in ZJ*x/*2K otherwise, and satisfies the first order ODE

(1 *−* 2*ax* + *x²*)*y* *′* + (*x − a*)*y* = 0*.* (14.0.7)

There is a unique solution to the non-homogenous ODE

(1 *−* 2*ax* + *x²*)*y* *′* + (*x − a*)*y* = 1

with coefficients in Q that is holomorphic and vanishes at 0; it is given by Z*x* <u>1 dt</u> *H*(*a,x*) := *√ √* 1 *−* 2*ax* + *x²*01 *−* 2*at* + *t²* <u>1</u> p 2 = *√* log *a − x −* 1 *−* 2*ax* + *x −* log(*a −* 1) (14.0.8) 1 *−* 2*ax* + *x²* 2 2 3 X*∞* <u>ax (3a − 1)x</u>*n* = *x* + + +*...* = *vn*(*a*)*x ∈* QJ*x*K*,* 2 6 *n*=0 and moreover the coefficients *vn*(*a*) satisfy [1*,*2*,...,n*]*vn*(*a*) *∈* Z if *a* is odd and satisfy [1*,*2*,...,n*]2 *n* *v* *n*(*a*) *∈* Z otherwise. By (14.0.8), we have the formula Z*x* 1 *a* + 1 1 *dt* *H*(*a,x*) *−* log *A*(*a,x*) = *√* *√* *√,* 2 *a −* 1 1 *−* 2*ax* + *x²a− a*2*−*11 *−* 2*at* + *t²* *√* whose right-hand side overconverges at the singularity *x* = *a − a² −* 1 due to multiplying (*−*1) monodromies of both factors after an analytic continuation along a simple loop enclosing that singularity. This is the same mechanism for overcon- vergence as in § 2.11.12, as well as in § 11.1with the canceling automorphy weights in the Eisenstein series *A* and the Eichler integral *B −* <u>1</u> 2 *L*(2*,χ−*3). The case at hand is readily seen to be equivalent, upon notational changes, to the respective ODEs (3.3.12) and formulas (3.3.8) arising from the diagonal Hermite–Pad´e table for the logarithm function, which we recounted in § 3.3.7and § 3.3.13. It follows that *v* *n*(*a*) 1 *a* + 1 lim *→* log (14.0.9) *n→∞ un*(*a*) 2 *a −* 1 sufficiently quickly to prove the irrationality of this quantity for any odd *a ≥* 3 or any even *a ≥* 4 in light of the inequalities *√*

5*.*828*...* = 3 + 2 2 *> e* = 2*.*718*...,*
*√*

7*.*872*...* = 4 + 15 *>* 2 *· e* = 5*.*43656*...*
If we let *a* = 1 + 2*m*, then <u>a + 1 1</u> log = log 1 +*,* *a −* 1 *m*

giving the irrationality of (14.0.5), as promised (with a pretty decent irrationality measure, improved further by Chudnovsky [Chu79,Chu83b] by a closer study of this argument). Now let us consider the arithmetic of the quantities <u>a + 1 b + 1</u> log log (14.0.10) *a −* 1 *b −* 1

for pairs of integers *a ̸*= *b*. From (14.0.9), it is obvious that

*v* *n*(*a*) *vn*(*b*) 1 *a* + 1 *b* + 1 lim *· →* log log*.* (14.0.11) *n→∞ un*(*a*) *un*(*b*) *a −* 1 *b −* 1

However, this certainly does not converge fast enough to prove irrationality of the right-hand side through any elementary analysis. We shall nevertheless see that as long as *a/b* is sufficiently close to 1, this quantity is approachable via our new methods based on the function-theoretic properties of the generating series themselves, and basic properties of the Hadamard product operation which allows to construct new *G*-functions with the desired Ap´ery limit. For each pair of integers *a,b ∈* Z ∖ *{−*1*,*0*,*1*}*, let us write

1 *a* + 1 1 *b* + 1

|a − 1 1|,|η := log b 2 a + 1 b|
|---|---|---|
|log 4 η a,b and P a,x) ⋆A PA (x 2 x² + 4 12 b² x² abx² − independent power series solutions. For example, for a putative solution 2 b) c n− 2 + b) c (x + 1) 4|= Ap´ery a ()) = 0: a² (2 + satisfy a recurrence of the form 1 n− 3|log a − 1 b − is already known. Our approach to the arithmetic properties η η a b limits. Let P n n x) ⋆ (b x n n X b,x) = u (a) n x² + 4 b² x² − 4 + 16 abx³ − 7 x⁴ a² + b²) x³ 1 are only apparent singularities, as long as (= 0 respectively. This follows both by general properties [Had1899] of the Hadamard product but can also be verified directly by computing the indicial 2) = 0), and then verifying that there are two linearly 2 − 4(a + b) (n − + (n − 2) c 2 n− 2 + ... ∈ QJ a,b,x p|

*η* *a*:= log*,* 2 *b −* 1 + 1 *η* *a,b*:= *ηaηb*:=*.* 1 We shall assume that *a ̸*= *±b*, as the irrationality and, indeed, the transcendence of *ηa,a*= *−ηa,−a*= *ηa* 2

of the product of the Ap´ery limits is via the Hadamard product of the underlying *G*-functions.

14.1. Hadamard products *⋆* denote
P the Hadamard product operation on power series: () := *anbnx* *n*. The func- tion *PA*(*x*) := *A*( *un*(*b*)*x* *n* (14.1.1)

## satisfies the following ODE M(

(*−*1 + *x*)*x*(1 + *x*)(1 *−* 4*abx − abx³* + *x⁴*)*y* *′′*

+ (*−*1 + 8*abx* + 5*x² −* 12*a²x² −* + 4*a²x⁴* + 4*b²x⁴ −* 8*abx⁵* + 3*x⁶*)*y* *′*

+ (*ab −* (*−*1 + 3*a²* + 3*b²*)*x* + 8 *− abx⁴* + *x⁵*)*y* = 0*.* (14.1.2) The points *x* = 1 and *x* = *− a − b*) *̸*= 0 and (*a* + *b*) *̸*

equation (which is *R*(*R −* P *c* *n*(*x* +

1) *n*, the coefficients *cn* (*a* + *b*) 2 *n*(*n −* 2)*cn*= 12(*a* + 2)*cn−*1(7*n −* 9)(*n −* 2)
+ 6(*a* (*...*) +*...,*

which implies that there is at least one solution of the form *x²* +*...*, but there is another of the form: <u>(x + 1)</u> 1 + *−* + 1K*,* 2 and the case of *x* = 1 is similar. The four roots of the quartic are exactly the products of the singularities of the order one ODEs, namely p (*a ± a² −* 1) *×* (*b ± b² −* 1)*.*

Basic Remark 14.1.3. If *a* and *b* are large and *a/b* is very close to one, then the four nonzero finite singularities of (14.1.2) are grouped as follows:

(1)One singularity *α* very close to 0.
(2)Two singularities very close to 1.

(3)One very large singularity (“close to *∞*”).
In addition to these, 0 and *∞* themselves are also (essential) singularities. We shall construct (assuming a linear relationship over Q between the quantities (14.0.3)) a function *H ∈* QJ*x*K with denominator type *τ* = [1*,*2*,*3*,...,n*] 2, satisfying a non- homogenous version of (14.1.2), and overconvergent beyond *α*. When considering functions on P¹ ∖ *{*0*,*1*, ∞}* with *τ* = [1*,*2*,...,n*] 2, we are required by § 2.9.5to choose an auxiliary function *φ* : D *→* C ∖ *{*1*}* with *φ*(0) = 0 and *φ* *−*1

(0) = 0.
If we restrict *φ* to the disc *D*(0*,*1 *− ε*) for any *ϵ ∈* (0*,*1*/*2], then the image of *φ* will avoid a small open ball containing 1 and an open ball containing *∞*, and satisfy #*φ* *−*1

(*α*) = 1. This is the type of setting where our holonomy bounds can be
applied, for we can include not only the (presumably non-existent!) functions *H*(*x*) and their derivatives, but also the pure functions on P¹ ∖ *{*0*,*1*, ∞}* the we devised in § 10. As a practical matter, our maps *φ* are of the form *λ ◦ ψ* or, in the equivalent P¹ ∖ *{*0*,*4*, ∞}* setting, *h ◦ ψ* for some map *ψ* : D *→* D, which we take as the Riemann map of a suitably chosen domain in D. But even though the function *λ* for example avoids 1 on D, to avoid the values within *ε* of 1 requires taking *ψ* to have significantly smaller conformal radius unless *ε* is extremely small. For example, if the image of *ψ*(D) inside D included the point 3*/*4, then *φ* = *λ ◦ ψ* on D would already include the value

## λ(3/4) = 0.9999999999999798332...

This numerology is ultimately what forces the hypothesis that *|m/n −* 1*|* is very small. *△*

14.1.4. *The overconvergent space.* We now consider solutions to a non-homogenous version of the product ODE (14.1.2). Denoting the corresponding differential op- erator of (14.1.2) by *M*, then we also have the following identities:
*M*(*H*(*a,x*) *⋆A*(*b,x*)) = *− b* + 3*ax −* 3*bx²* + *ax³,*

*M*(*A*(*a,x*) *⋆H*(*b,x*)) = *− a* + 3*bx −* 3*ax²* + *bx³,*

*M*(*H*(*a,x*) *⋆H*(*b,x*)) = *−* 1 + 2*x² − x⁴.*

We further claim that the functions: X *Pa*:= (*H*(*a,x*) *− ηaA*(*a,x*)) *⋆A*(*b,x*) = (*vn*(*a*) *− ηaun*(*a*))*un*(*b*)*x* *n* *,* X *Pb*:= *A*(*a,x*) *⋆* (*H*(*b,x*) *− ηbA*(*b,x*)) = *un*(*a*)(*vn*(*b*) *− ηban*(*b*))*x* *n* *,*

*Pab*:= *H*(*a,x*) *⋆H*(*b,x*) *− ηa,bA*(*a,x*) *⋆A*(*b,x*) X (14.1.5) = (*vn*(*a*)*vn*(*b*) *− ηa,bun*(*a*)*un*(*b*))*x* *n* X = *ηaun*(*a*) (*vn*(*b*) *− ηbun*(*b*)) + *ηb*(*vn*(*a*) *− ηaun*(*a*))*un*(*b*) *x* *n* X + (*vn*(*a*) *− ηaun*(*a*)) (*vn*(*b*) *− ηbun*(*b*))*x* *n*

*√ √* are overconvergent beyond the smallest cusp (*a − a² −* 1)(*b − b² −* 1). This follows from the bounds p *|vn*(*a*) *− ηaun*(*a*)*|* = *O*((*a − a² −* 1) *n*(1*−ϵ*) )*,* p *|vn*(*b*) *− ηbun*(*b*)*|* = *O*((*b − b² −* 1) *n*(1*−ϵ*) )*,*

together with p *|vn*(*a*)*|, |un*(*a*)*|* = *O*((*a* + *a² −* 1) *n*(1+*ϵ*) )*,* p *|vn*(*b*)*|, |un*(*b*)*|* = *O*((*b* + *b² −* 1) *n*(1+*ϵ*) )*.* Another way to express the power series decomposition of *Pab*in the last two lines of (14.1.5) is as follows:

*Pab*= *ηaA*(*a,x*) *⋆* (*H*(*b,x*) *− ηbA*(*b,x*)) + *ηb*(*H*(*a,x*) *− ηaA*(*a,x*)) *∗ A*(*b,x*)

+ (*H*(*a,x*) *− ηaA*(*a,x*)) *⋆* (*H*(*b,x*) *− ηbA*(*b,x*))

The general fact [Had1899] that we exploited here is the overconvergence of the Hadamard product of any set of holonomic power series, at least one among which is an overconvergent branch in the sense of § 2.9. This was essentially combined with the Jacobson identity 1 *− xy* = (1 *− x*) + (1 *− y*) *−* (1 *− x*)(1 *− y*), familiar for example from the proof of the nilpotence of the augmentation ideal of the F*p*-group ring of a finite *p*-group.

14.1.6. *Construction of the unlikely G-function.* Assume now and until the end of the proof of Theorem14.0.1that there exist integers *r₀*, *ra*, *rb*, and *rab*not all zero such that
*r* *a* *η* *a*+ *rbηb*+ *rabηa,b*= *r₀.* (14.1.7) Then the linear combination *P* := *raPa*+ *rbPb*+ *rabPab*

## = raH(a,x) ⋆A(b,x) + rbA(a,x) ⋆H(b,x)

+ *rabH*(*a,x*) *⋆H*(*b,x*) + *r₀A*(*a,x*) *⋆A*(*b,x*) (14.1.8) X = *cn*(*a,b*)*x* *n* *∈* QJ*x*K

is also from the overconvergent space § 14.1.4, but now it has rational coeffi- cients. This is the *G*-function, contingent upon our absurd hypothesis of a lin- ear dependency (14.1.7), that will ultimately be rejected by our holonomy bounds. The analytic properties of this unlikely function follow from the overconvergence in § 14.1.4; we now collect the arithmetic properties. If both *a* and *b* are odd,
then *un*(*a*)*,un*(*b*) *∈* Z and moreover both [1*,*2*,...,n*]*vn*(*a*) and [1*,*2*,...,n*]*vn*(*b*) lie
in Z. Therefore, in the Hadamard products construction,

[1*,*2*,...,n*] 2 *c* *n*(*a,b*) *∈* Z*.* Moreover, with *a* = 1 + 2*m* and *b* = 1 + 2*n*, the non-existence of a linear relation- ship (14.1.7) is exactly the thesis of TheoremC. (The conditions *a,b ∈* Z∖*{−*1*,*0*,*1*}* become *m,n ∈* Z ∖ *{−*1*,*0*}*.) Thus to prove TheoremCit suffices to assume the existence of a relationship (14.1.7) and a function *P* (*x*) as in (14.1.8), and establish a contradiction.

Definition 14.1.9. With *ra*, *rb*, and *rab*satisfying (14.1.7), let *P* (*x*) be defined as in equation (14.1.8), and let

<u>x</u> *G*(*y*) := *P* (*x*) + *P ∈* QJ*y*K*.* *x −* 1

With *PA*(*x*) = *A*(*a,x*) *⋆A*(*b,x*) as in (14.1.1), let

*x* *GA*(*y*) := *PA*(*x*) + *PA,* *x −* 1

hence *GA*(*y*) *∈* ZJ*y*K if *a,b* are odd, and *GA*(*y*) *∈* Z[1*/*2]J*y*K otherwise. *△*

As in the proof of TheoremA, we will work with the *Y₀*(2) picture in the dictio- nary of § 9, and refute the existence of a *G*-function *G ∈* QJ*y*K (contingent upon the existence of a relation (14.1.7)), of the denominators type [1*,...,*2*n*] 2 and “close to” the P¹ ∖ *{*0*,*4*, ∞}* type that we studied in § 10. We record the following properties of *G* in Proposition14.1.11below, after the following definitions:

<u>x</u> Definition 14.1.10. Let *ya±,b±* denote the *y* := *π*(*x*) = *x* + images of *x −* 1 p p *x* = *a ± a² −* 1 *b ± b² −* 1*,*

where all four pairs of signs are being considered. Let *L* denote the pushforward of *M* under *π*, so that *L*(*GA*(*y*)) = 0. *△*

Recall that our present discussion is conditional on supposing a Z-linear rela- tion (14.1.7). At this point, we make the additional assumption that the inte- gers *a,b ∈* Z ∖ *{±*1*}* are odd.

Proposition 14.1.11. *With a,b ∈* Z ∖ *{±*1*} odd, the functions G*(*y*) *∈* QJ*y*K *and GA*(*y*) *∈* QJ*y*K *of § 14.1.9have denominator types* [1*,...,*2*n*] 2 *and* 1*, respec-* *tively. Moreover, L*(*GA*(*y*)) = 0 *and L*(*G*(*y*)) *∈* Q[*y*] *for some non-zero linear* *differential operator L over* Q(*y*) *satisfying:*

*(1) L has no singularities besides y ∈* 0*,*4*,ya±,b±, ∞.*
*(2) L has* Z*/*2 *local monodromy around the singularity y* = 4*.* We shall write down *L* explicitly in § 14.2below; the exact form of the polyno-
mial *L*(*G*(*y*)) *∈* Q[*a,b,y*] can be computed but will not be important.

14.2. The differential equation *L*(*GA*) = 0. Before giving the statement and proof of Lemma14.3.1(the analog of of Lemma12.1.1), we shall examine the ODE *L*(*GA*) = 0 in more detail. Because of the length of this computation, it makes more sense to present it separately rather than interweave it with the proof of Lemma14.3.1, compared to the corresponding facts concerning the Zagier functions which are proved during the proof of Lemma12.1.1. However, the reader may well want to look ahead to the statement of Lemma14.3.1to see where we are going. One can compute from (14.1.2) the following explicit form of *L*:
X4

(*i*)
*L*(*GA*) = *ci*(*y*)*GA* (*y*) = 0*,* *i*=0

where *ci*(*y*) are certain polynomials with

## c₀(y) = R₁₂(y)

## c₁(y) = R₁₆,A(y)

## c₂(y) = yR₁₆,B(y) (14.2.1)

## c₃(y) = y²(y − 4)R₁₅(y)

## c₄(y) = (y − 4) y³R₄(y)R₁₀(y).

Here *Rd*(*y*) denotes an irreducible polynomial of degree *d* (with respect to *y*) in Q(*a,b,y*), and the subscripts *A* and *B* denote that *R₁₆,A*and *R₁₆,B*are dis- tinct. The polynomial

4<u>x</u> (1 *− x*) *R₄ x* + *x −* 1

*√ √* has (*a ± a² −* 1)(*b ± b² −* 1) as 4 of its 8 roots, together with the images of these roots under the involution *w*(*x*) = *x/*(*x −* 1). In particular, the roots of *R₄*(*y*) are the singularities *ya±,b±* of *L*. The polynomial *R₄*(*y*) is given explicitly by

*R₄*(*y*) = 1 + 4*y −* 8*a²y −* 4*aby −* 8*b²y* + 16*a²b²y* + 4*y² −* 12*a²y²* + 16*a⁴y²*

+ 20*aby² −* 16*a³by² −* 12*b²y² −* 16*ab³y²* + 16*b⁴y² −* 8*a²y³* + 16*aby³*

*−* 16*a³by³ −* 8*b²y³* + 32*a²b²y³ −* 16*ab³y³* + 4*a²y⁴ −* 8*aby⁴* + 4*b²y⁴,*

Unlike with *R₄*(*y*) or the other accompanying powers of *y* and (*y −* 4) appearing in *c₄*(*y*) of (14.2.1), the roots of *R₁₀*(*y*) are not genuine singularities of *L*. More precisely, this is true if the roots of *R₁₀*(*y*) are distinct from those of *R₄*(*y*)*y*(*y −*4), and this will hold under our assumptions by Lemma14.2.6and Lemma14.2.4

proved below. The polynomial *R₁₀*(*y*) is given explicitly by

4*a²b²* + 9*y −* 27*a²y −* 102*aby* + 144*a³by −* 27*b²y* + 207*a²b²y −* 128*a⁴b²y*

+ 144*ab³y −* 160*a³b³y −* 128*a²b⁴y* + 64*y² −* 93*a²y²* + 228*a⁴y² −* 284*aby²* + 740*a³by²*

*−* 992*a⁵by² −* 93*b²y² −* 818*a²b²y² −* 16*a⁴b²y²* + 740*ab³y²* + 1208*a³b³y²* + 228*b⁴y² −* 16*a²b⁴y²*

+ 64*a⁴b⁴y² −* 992*ab⁵y²* + 164*y³ −* 132*a²y³ −* 804*a⁴y³* + 432*a⁶y³ −* 100*aby³* + 1218*a³by³*

+ 2360*a⁵by³ −* 1536*a⁷by³ −* 132*b²y³ −* 1108*a²b²y³ −* 856*a⁴b²y³* + 1856*a⁶b²y³* + 1218*ab³y³*

*−* 3120*a³b³y³ −* 448*a⁵b³y³ −* 804*b⁴y³ −* 856*a²b⁴y³ −* 16*a⁴b⁴y³* + 2360*ab⁵y³ −* 448*a³b⁵y³* + 432*b⁶y³*

+ 1856*a²b⁶y³ −* 1536*ab⁷y³* + 168*y⁴ −* 18*a²y⁴ −* 1476*a⁴y⁴* + 432*a⁶y⁴ −* 108*aby⁴ −* 840*a³by⁴*

+ 688*a⁵by⁴* + 384*a⁷by⁴ −* 18*b²y⁴* + 4384*a²b²y⁴ −* 8864*a⁴b²y⁴* + 4384*a⁶b²y⁴ −* 840*ab³y⁴*

+ 15744*a³b³y⁴ −* 11744*a⁵b³y⁴ −* 1476*b⁴y⁴ −* 8864*a²b⁴y⁴* + 13920*a⁴b⁴y⁴* + 688*ab⁵y⁴ −* 11744*a³b⁵y⁴*

+ 432*b⁶y⁴* + 4384*a²b⁶y⁴* + 384*ab⁷y⁴* + 32*y⁵* + 180*a²y⁵* + 2467*a⁴y⁵* + 792*a⁶y⁵ −* 720*a⁸y⁵*

*−* 424*aby⁵ −* 4228*a³by⁵* + 440*a⁵by⁵* + 1824*a⁷by⁵* + 180*b²y⁵* + 3554*a²b²y⁵*

*−* 15928*a⁴b²y⁵* + 5104*a⁶b²y⁵ −* 4228*ab³y⁵* + 29392*a³b³y⁵ −* 25088*a⁵b³y⁵* + 2467*b⁴y⁵*

*−* 15928*a²b⁴y⁵* + 37760*a⁴b⁴y⁵* + 440*ab⁵y⁵ −* 25088*a³b⁵y⁵* + 792*b⁶y⁵* + 5104*a²b⁶y⁵* + 1824*ab⁷y⁵*

*−* 720*b⁸y⁵ −* 32*y⁶ −* 336*a²y⁶* + 258*a⁴y⁶ −* 3840*a⁶y⁶* + 480*a⁸y⁶* + 736*aby⁶* + 1064*a³by⁶*

+ 6680*a⁵by⁶ −* 4320*a⁷by⁶ −* 336*b²y⁶ −* 2676*a²b²y⁶* + 6976*a⁴b²y⁶* + 10688*a⁶b²y⁶* + 1064*ab³y⁶*

*−* 19632*a³b³y⁶ −* 12256*a⁵b³y⁶* + 258*b⁴y⁶* + 6976*a²b⁴y⁶* + 10816*a⁴b⁴y⁶* + 6680*ab⁵y⁶ −* 12256*a³b⁵y⁶*

*−* 3840*b⁶y⁶* + 10688*a²b⁶y⁶ −* 4320*ab⁷y⁶* + 480*b⁸y⁶ −* 576*a²y⁷ −* 1392*a⁴y⁷* + 4368*a⁶y⁷* + 1152*aby⁷*

+ 5312*a³by⁷ −* 12848*a⁵by⁷* + 576*a⁷by⁷ −* 576*b²y⁷ −* 7840*a²b²y⁷* + 12912*a⁴b²y⁷ −* 1104*a⁶b²y⁷*

+ 5312*ab³y⁷ −* 8864*a³b³y⁷ −* 768*a⁵b³y⁷ −* 1392*b⁴y⁷* + 12912*a²b⁴y⁷* + 2592*a⁴b⁴y⁷ −* 12848*ab⁵y⁷*

*−* 768*a³b⁵y⁷* + 4368*b⁶y⁷ −* 1104*a²b⁶y⁷* + 576*ab⁷y⁷* + 192*a²y⁸* + 168*a⁴y⁸ −* 960*a⁶y⁸*

*−* 384*aby⁸ −* 864*a³by⁸* + 1568*a⁵by⁸* + 192*b²y⁸* + 1392*a²b²y⁸* + 2368*a⁴b²y⁸ −* 288*a⁶b²y⁸*

*−* 864*ab³y⁸ −* 5952*a³b³y⁸* + 1152*a⁵b³y⁸* + 168*b⁴y⁸* + 2368*a²b⁴y⁸ −* 1728*a⁴b⁴y⁸* + 1568*ab⁵y⁸*

+ 1152*a³b⁵y⁸ −* 960*b⁶y⁸ −* 288*a²b⁶y⁸* + 160*a⁴y⁹ −* 640*a³by⁹* + 448*a⁵by⁹* + 960*a²b²y⁹*

*−* 1792*a⁴b²y⁹ −* 640*ab³y⁹* + 2688*a³b³y⁹* + 160*b⁴y⁹ −* 1792*a²b⁴y⁹* + 448*ab⁵y⁹ −* 32*a⁴y¹⁰*

+ 128*a³by¹⁰ −* 192*a²b²y¹⁰* + 128*ab³y¹⁰ −* 32*b⁴y¹⁰.*

We also find that

*c₃*(*y*) *d* (*y −* 4) 3 *y⁵R₄*(*y*) 3 = log*.* *c₄*(*y*) *dy R₁₀*(*y*)

We compute that the discriminant of *R₁₀*(*y*) has the form (up to an element of Q *×* ):

∆*y*(*R₁₀*(*y*)) = (*a − b*) 12 (*a* + *b*) 6 (1 + 4*a² −* 4*ab*)(1 + 4*b² −* 2*ab*) 2 2 (14.2.2) *×* (*−*3 + 4*a −* 4*ab* + 4*b*)Φ₁₄(*a,b*)Φ₇₉(*a,b*)*,*

where Φ*d*(*a,b*) *∈* Q(*a,b*) is irreducible, satisfies Φ*d*(*a,b*) = Φ*d*(*b,a*), and is of de- gree *d* when considered as a univariate polynomial in either *a* or *b*. We also compute the resultant Res*y*(*R₄*(*y*)*,R₁₀*(*y*)) to be, up to a non-zero rational scalar; equal to

(*a − b*) 8 (*a* + *b*) 6 (1 + 4*a² −* 4*ab*)(1 + 4*b² −* 2*ab*) (14.2.3) *×* (*−*3 + 4*a −* 4*ab* + 4*b*) (9 + 16*a −* 40*ab* + 16*b*)Φ₂₆(*a,b*)*.*

It is easy to verify (reduce modulo 2) that none of the quadratic factors vanish for integer *a,b ∈* Z and any of the Φ above. One strongly suspects that there are no other integral solutions to Φ*d*(*a,b*) = 0 for the other *d* except for certain degenerate solutions for some of these polynomials when *a* = *b* or *a* = *−b*. The general Siegel theorem [Zan14, § II.I], see also [BG06, Thm. 7.3.9], certainly guarantees that every irreducible nonrational affine algebraic curve has at most a finite number of integral points; and here, as each of the polynomials Φ₁₄*,*Φ₂₆, and Φ₇₉ turns out to have its highest degree homogeneous piece divisible by *ab*(*a − b*) (the degrees of these polynomials are, respectively, 18*,*34, and 92), and hence is not proportional to a power of an irreducible polynomial over Q, Runge’s method [BG06, § 9.6.5] (see also [Mas16, § 4] for a gentle and practical introduction) provides in principle an exhaustive algorithm to enumerate all the integer solutions of these equations. For our purposes here, since we are studying the pairs (*a,b*) with *|a| ≍ |b|*, we shall exploit this hypothesis in the sequel as it spares us the routine but grueling task of carrying out these computations.

Lemma 14.2.4. *Assume that a,b ∈* Z ∖ *{*1*,*0*, −*1*} with a ̸*= *±b satisfy one of the* *following inequalities:* *a* 1 *a* 1 *−* 1 *<,* + 1 *<.* *b* 2 *b* 2 *Then:*

*(1) R₄*(*y*) *is irreducible.*
*(2) R₁₀*(*y*) *is co-prime to R₄*(*y*)*. In particular, the resultant (14.2.3) is non-* *vanishing.*
*x √* 2 *√* 2 *Proof.* The roots of *R₄ x* + include (*a − a −* 1)(*b − b −* 1) as a root. *√* <u>x − 1</u> *√* Hence, if we show that Q( *a² −* 1) and Q( *b² −* 1) are distinct non-trivial real quadratic fields, then *R₄*(*y*) is absolutely irreducible since it has at least one root of degree 4. The assumptions on *√* *a√*<u>and b</u> certainly imply that *a²−*1 and *b²−*1 are not squares, so Q( *a² −* 1) and Q( *b² −* 1) are quadratic fields. If they define the same field, then there exist integers *D,X,Y ∈* Z with *D* squarefree such that (*a² −* 1) = *X²D* and (*b² −* 1) = *Y* 2 *D*, and so (*a,X*) and (*b,Y*) are solutions to the Pell equation *u² − Dv²* = 1. Let us consider the case when *a > b >* 0, the proof applies in the other cases *mutatis mutandis*. After checking the small cases explicitly, we may assume that *b ≥* 8 (note that bounding *√* <u>b</u> also bounds *a*). We deduce that, for positive algebraic integer unit *ε >* 1 in Q( *D*), there is an equality *√ √* (*a* + *X D*) = *ε*(*b* + *Y D*)*.*

The left hand side lies in the interval [2*a −* 1*,*2*a*]. The right hand side lies in the interval *ε*[2*b −* 1*,*2*b*]. Hence

2*a a/b* 3*/*2 16 1 *< ε <* = <u>1</u> *≤* =*.* (14.2.5) 2*b −* 1 1 *−* 2*b* 1 *−* 1*/*16 10

On the other hand, any unit *ε >* 1 of a real quadratic field satisfies *√* <u>5 + 1 16</u> *ε ≥ >,* 2 10 contradicting equation (14.2.5). The first claim follows. Now if *R₁₀*(*y*) has a com- mon factor with *R₄*(*y*), it must be divisible by *R₄*(*y*). However, we may now

synthetically divide one polynomial by the other and the four coefficients of the re- maining polynomial of degree *≤* 3 must all be zero. But there are no such solutions in *a* and *b* to these four equations — already taking the resultant of any two of them gives an explicit polynomial in *a* with no integers roots in Z ∖ *{−*1*,*0*,*1*}*. □

We also have the following slightly unpleasant calculus exercise:

Lemma 14.2.6. *Assume that a,b ∈* Z ∖ *{*1*,*0*, −*1*} satisfy:*

<u>a 1</u> 0 *< −* 1 *<* 3 *.* *b* 10

*Then R₁₀*(*y*) *is separable. Moreover,* Res*y*(*R₁₀*(*y*)*,y*(4 *− y*)) *which equals*

48*a²b²*(9 + 16*a² −* 40*ab* + 16*b²*)(*−*45 + 80*a² −* 128*ab* + 80*b²*)Φ₄(*a,b*)

*is non-vanishing.*

*Proof.* Let *ε* = 1*/*1000. First let us consider ∆*y*(*R₁₀*(*y*)) as a polynomial where the coefficient *a* varies while *b ∈* Z is fixed. From (14.2.2), the only factors which could possibly vanish for *a ∈* Z are Φ₁₄(*a,b*) and Φ₇₉(*a,b*). We examine each of these cases in turn. Consider the case of Φ₁₄(*a,b*), and with *a* and *b* of the same sign. Let *b* = *a*(1 + *x*), so *|x|≤ ε*. Then

<u>Φ₁₄(a,a(1 + x))</u>*−*2 *−*2 *−*2 2 4 = *Q₄*(*x*) + *a Q₂*(*x*) + *a Q₀*(*x*)(*ax*) Φ₁₄(*a,a*)*x a* X 12(14.2.7) <u>Ψ−1,12(a)</u>*i*<u>Ψi,12(a)</u> + 3 + *x* 4 *,* *a* (*ax*)Φ₁₄(*a,a*) *i*=0 *a* Φ₁₄(*a,a*))

where Ψ*i,*12for *i* = *−*1*,...,*12 are explicit polynomials in *a* of degree at most 12, and *Qi*(*x*) is an explicit polynomial in *x* with *Qi*(0) *̸*= 0. Moreover, *Q₄*(0) = 2 and is bounded below on the interval *x ∈* [*−*1*/*1000*,*1*/*1000] by something only very slightly less than 2. Now we exploit the fact that *b ∈* Z is an integer to deduce that *ax ∈* Z, and so *|ax|≥* 1. But assuming *|ax|≥* 1 and *|x|≤* 1*/*1000, all the other terms in (14.2.7) are clearly of order *O*(*a* *−*2 ) with explicitly computable constants, and so with the na¨ıve triangle inequality bound, the left-hand side does not vanish as soon as *a* is large enough. To be completely explicit, we find that, for *|a|≥* 1000,

*|Q₄*(*x*)*|≥* 1*.*984*,*

*|Q₀*(*x*)*|, |Q₂*(*x*)*|≤* 10 *−*5 *,*

<u>Ψ−1,12(a)</u>*−*10 3 *≤* 10*,* *a* Φ₁₄(*a,a*) <u>Ψi,12(a)</u>*−*10 4 *≤* 10*, i* = 0*,...,*12 *a* Φ₁₄(*a,a*)

from which the non-vanishing of Φ₁₄(*a,b*) comfortably follows from equation (14.2.7). For *|a| <* 1000, note that there are no integers *b* satisfying the assumed inequalities on *a* and *b*. Alternatively, for any integer *|a|≤* 1000, one can check that Φ(*a,b*) = 0 has no integer roots except for (*a,b*) = (1*,*1) and (*−*1*, −*1). The argument

for Φ₇₉(*a,b*) is entirely similar. The analogue of (14.2.7) in this case is

<u>Φ₇₉(a,a(1 + x))</u> 24 12 = *Q₂₄*(*x*) *a x* Φ₇₉(*a,a*) X5 + *a* *−*2*−*2*i* *Q₂₂−*4*i*(*x*)(*ax*) *−*2*i* + *a* *−*2*−*2*i* *Q₂₀−*4*i*(*x*)(*ax*) *−*2*i−*2

*i*=0 X 11 <u>Ψ−i,68(a)</u> X 67 <u>Ψi,68(a)</u> + 24*−i i* + 24 *x* *i*

*i*=1 *a* Φ₇₉(*a,a*)(*ax*) *i*=0 *a* Φ₇₉(*a,a*) (14.2.8) Where Ψ*i,*68(*a*) has degree at most 68, and Φ₇₉(*a,a*) has degree 70. Precisely the same argument as above holds (for *|a| ≥* 1000), again with a (very) comfortable margin, namely, *|Q₂₄*(*x*)*|≥* 173210*,*

*a* *−*2 *|Qk*(*x*)*|≤* 30*,* 1 *≤ k ≤* 12*,*

<u>aΨ−i,68(a)</u>*−*20 24*−i* *≤* 10*, i* = 1*,...,*11 *a* Φ₇₉(*a,a*) <u>Ψi,68(a)</u>*−*20 24 *≤* 10*, i* = 0*,...,*67*.* *a* Φ₁₄(*a,a*) □

14.3. Linear Independence of pure functions and functions arising from *G*. Now, in a manner similar to § 12.1(and with corresponding notation!), we have the following analogue of Lemma12.1.1. (Remark12.1.2concerning Lemma12.1.1 is equally relevant in this case.) Lemma 14.3.1 (17 functions, logarithmic version). *Assume that a and b satisfy* *the assumptions of Lemma14.2.6. Then the ten functions* Z Z Z Z
*′* <u>G(y) − G(0) G(y) − G(0) − G (0)y</u> *yG*(*y*)*dy, G*(*y*)*dy, dy,* 2 *dy,* *y y* Z*′ ′′ y*2Z*′ ′′ y*2*′′′ y*3 <u>G(y) − G(0) − G (0)y − G (0)</u> <u>2</u> <u>G(y) − G(0) − G (0)y − G (0)</u> <u>2</u> <u>− G (0)</u> <u>6</u> 3 *dy,* 4 *dy,* *y y* *G*(*y*)*,G* *′*

(*y*)*,G* *′′*
(*y*)*,G* *′′′*
(*y*)*,*
*together with the seven functions Bi*(*y*) *for i* = 1*,...,*7*, are linearly independent* *over* C(*y*)*.*

*Proof.* We proceed exactly as in the proof of Lemma12.1.1. Namely, using a monodromy argument we replace *G*(*y*) by *G*b(*y*) and then with ∆ = *G*b(*y*) *− G*(*y*) we reduce to having to show that a certain combination of derivatives and integrals of ∆ only are linearly independent. However, ∆ will now be a homogenous solution to the ODE *L* = 0, and so it suffices to consider the case ∆(*y*) = *GA*(*y*). As in the proof of Lemma12.1.1, we are reduced to an equation of the form

X1 Z X3

(*i*)
*aiGA*(*y*)*y* *i* *dy* = *bi*(*y*)*GA* (*y*)*.* (14.3.2) *i*=*−*4 *i*=0 which we analyze by considering the local expansions at the singular points of *L* described in Proposition14.1.11.

Here the roots of *R₄*(*y*) are genuine singularities of the ODE, whereas the roots of *R₁₀*(*y*) are not. Now, writing X*∞* *i* *b₃*(*y*) = *ri*(*y − α*)*,* *i*=*N* with *N* = *Nα*and *ri*= *ri,α*, just as in the proof of Lemma12.1.1, we have:

*′*<u>c₃(y)</u> *b₃*(*y*) + *b₂*(*y*) *− b₃*(*y*) = 0*,* *c₄*(*y*)

*′*<u>c₂(y)</u> *b₂*(*y*) + *b₁*(*y*) *− b₃*(*y*) = 0*,* *c₄*(*y*) (14.3.3) *′*<u>c₁(y)</u> *b₁*(*y*) + *b₀*(*y*) *− b₃*(*y*) = 0*,* *c₄*(*y*) X1 *′*<u>c₀(y)</u>*i* *b₀*(*y*) *− b₃*(*y*) = *aiy,* *c₄*(*y*) *i*=*−*4 and inductively solving for *bi*(*y*) the last equality in equation (14.3.3) around vari- ous *α* is as follows:

(1)If *α* = 0, the last equality becomes:

||1|2|
|---|---|---|
||i=−4 i||
|1 i=−4 i|i||
|1|i|2|
|i=−4|i||
|1|i||
|i=−4|i||
|||N ∞|
|||i=N i|
|1|i|2|
|i=−4|i||

X <u>−1</u> *i* 2 *N −*4 *a y* = (3 *− N*) (5 *−* 2*N*) *rNy* +*...* 4

(2)If *α* = 4, it becomes: X <u>−1</u>
*N −*4 *a y* = (3 *− N*)(2 *− N*)(5 *−* 2*N*)(3 *−* 2*N*)*rN*(*y −* 4) +*...* 4

(3)If *α* is a root *β* of *R₄*(*y*), the last equality becomes: X
*N −*4 *a y* = *−*(3 *− N*) (2 *− N*)(1 *− N*)*rN*(*zy − α*) +*...*

(4)If *α* is a root *γ* of *R₁₀*(*y*), X
*N −*4 *a y* = (3 *− N*)(2 *− N*)(1 *− N*)(1 + *N*)*rN*(*y − α*) +*...*

X *−i*

(5)At *α →∞*, with *b₃*(*y*) = *y r y*, we have X
*N −*4 *N −*4 *a y* = *−*(5 *− N*)(4 *− N*) (3 *− N*)*rNz rNy* +*...*

From these we deduce that: *N₀ ≥* 0 *N₄ ≥* 2 *Nβ≥* 1 (14.3.4) *Nγ≥ −* 1 *N∞≤* 5*.*

This allows us to write: <u>(y − 4)</u> 2 <u>R₄(y)</u> *b₃*(*y*) = *Q*(*y*)*,* (14.3.5) *R₁₀*(*y*) Hence we may write

*Q*(*y*) = *q₀* + *q₁y* + *q₂y²* +*...q₉y⁹.*

We find that, as a ratio of polynomials in *y*, we have

X1<u>S₄₂(y)</u> *aiy* *i* = 4 4 (14.3.6) *i*=*−*4 *y R₁₀*(*y*)

for a polynomial *S₄₂*(*y*) *∈* Q(*a,b,y*) of degree 42. Note for degree reasons, this already implies that *a₁* = *a₀* = *a−*1= 0), Now solving for *q₀,...,q₉* in order to account for a single factor of *R₁₀*(*y*), we obtain a system of 10 linear equations in 10 unknowns. If we take the corresponding determinant of the matrix, we obtain a (symmetric) polynomial in *a* and *b* of the form:

(*a − b*) 98 *a⁴b⁴*(*a* + *b*) 12 (1 + 4*a² −* 4*ab*) 2 (1 + 4*b² −* 4*ab*)(*−*3 + 4*a² −* 4*ab* + 4*b²*) 2

(9 + 16*a² −* 40*ab* + 16*b²*) 2 (*−*45 + 80*a² −* 128*ab* + 80*b²*) 2

Φ₄(*a,b*)Φ₆(*a,b*)Φ₁₄(*a,b*)Φ₂₆(*a,b*)Φ₇₉(*a,b*)*.* But each of these irreducibles factor is also a factor of

∆*yR₁₀*(*y*)Res*y*(*R₁₀*(*y*)*R₄*(*y*))Res*y*(*R₁₀*(*y*)*,y*(*y −* 4))*,*

which under our assumptions do not vanish by Lemmas14.2.4and14.2.6respec- tively. Hence the determinant is non-zero, which means that the *qi*= 0, but then all the *ai*are zero, and there are no linear relationships, as claimed. □

14.4. Location of the singularities. As noted in Proposition14.1.11, the singu- larities of *L* in the *Y₀*(2) domain away from 0*,*4*, ∞* are located at the points *ya±,b±* of Definition14.1.10, given by the *y* := *x²/*(*x −* 1) = *x* + *x/*(*x −* 1) images of
p p *x* = *a ± a² −* 1 *b ± b² −* 1*.*

Let us assume that *ε <* 10 *−*6, and that <u>m</u> *−* 1 *< ε.* *n* If *m* and *n* are distinct integers, then 1 *≤ |m − n| < |n|ε*, so *|m|, |n| ≥ ε* *−*1. Let *a√*<u>= 2m</u> + 1 and *√* <u>b = 2</u>*n* + 1. An elementary computation shows that, if *η* = (*a* + *a² −* 1)(*b − b² −* 1), that

*η* <u>1</u> *η* + *>.* *η −* 1 *ε* *√ √* 2 On the other hand, if *ξ* = (*a − a² −* 1)(*b − b² −* 1), and if *a ≥ b*, then *ξ < ε /*4, and *ξ* <u>ε⁴</u> *ξ* + *≤.* *ξ −* 1 16 Moreover, *ξ* *−*1 *>* 4*/ε²*, and

*−*1*ξ* *−*1 16 1 *ξ* + *−*1 *>* 2 *>.* *ξ −* 1 *ε ε*

It follows that the singularities of *L* are all contained either within the disc

*D*(0*,ε⁴/*16) = *D*(0*,*10 *−*12 2 *−*4 )*,*

## or outside the disc

*D*(0*,ε* *−*1 ) = *D*(0*,*10 6 )*.*

14.5. The proof of TheoremC. The overall argument is entirely similar to § 13. A putative Z-linear dependency (14.1.7) with odd integers *a,b ∈* Z ∖ *{±*1*}* reduces to the general Z-linear dependency
1 1 1 1 2*ra*log 1 + + 2*rb*log 1 + + *rab*log 1 + log 1 + = 4*r₀,* *m m m n*

writing *a* = 2*m* + 1*,b* = 2*n* + 1. We want to prove that there is no such relation if 0 *< |*1*−m/n| <* 10 *−*6, and we argue for the contradiction. By Proposition14.1.11, the supposed relation produces a *G*-function with unlikely analytic and arithmetic properties, including denominator type [1*,...,*2*n*] 2, which Lemma14.3.1promotes to some further associated functions, giving with § 10a totality of 17 functions of type *n*[1*,...,*2*n*] 2 and linearly independent over Q(*y*). We are now in a position to reject by this *G*-function an application of either one among Theorems6.0.2,7.0.1, or7.1.13. All these theorems are to be used after changing the letter *x* of their respective statements to the symmetrization letter *y* := *x²/*(*x −* 1), and with the following ordered list *{fi}* 17 *i*=1of 17 functions in Lemma14.3.1:

*B₁*(*y*)*, B₂*(*y*)*, B₃*(*y*); *B₄*(*y*)*, B₅*(*y*)*, G*(*y*)*, G* *′*

(*y*)*, G* *′′*
(*y*)*, G* *′′′*
(*y*);
Z Z Z <u>G(y) − G(0)</u> *B₆*(*y*)*, B₇*(*y*)*, yG*(*y*)*dy, G*(*y*)*dy, dy,* *y* Z *′* Z*′ ′′* <u>y</u>2 <u>G(y) − G(0) − G (0)y G(y) − G(0) − G (0)y − G (0)2</u> 2 *dy,* 3 *dy,* *y y* Z*′ ′′* <u>y</u>2*′′′* <u>y</u>3 <u>G(y) − G(0) − G (0)y − G (0)</u> <u>2</u> <u>− G (0)</u> <u>6</u> 4 *dy.* *y*

See (10.1.2), (10.1.4), and (10.2.1) for the functions *B₁,...,B₇*, and Definition14.1.9 for the function *G* (which in the end will not exist). The principal denominator types for this ordered list of functions forms the 17 *×* 2 array

t 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 b :=*,* 0 0 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2

and the added integrations vector is

## e := (0,0,1; 0,0,0,0,0,0; 1,1,1,1,1,1,1,1).

For the ambient analytic map *φ ∈ O*(D) we now select *φ* := *h ◦ ψ*, where — yet again — *h* is the *Y₀*(2) hauptmodul written in the *τ* = *i∞* cusp-filling coordinate *q* = *e²* *πiτ* on the disc by the power series formula (9.0.1), and *ψ* : D *→* D is the holomorphic mapping from § A.6. Corollary9.0.19now applies with Proposition14.1.11, taking Σ⁰ *Y* 0

(2) := *{ya−,b−}* to be the *y* := *x* + *w*(*x*) = *x²/*(*x −*1)

Figure 14.5.1. The *ξ ∈* [1*.*5*,*2] fragment of the graph of

(2*/*17 2

)(9*ξ* + *Iξ* 17
(*ξ*)), displaying the interval *ξ ∈* [1*.*7*,*1*.*78] being
contained in the range of minimizer.

image of n p p o Σ⁰*Y* (2):= (*a − a² −* 1)(*b − b² −* 1)

<u>1</u> = *√ √*; (2*n* + 1 + 2 *n²* + *n*)(2*m* + 1 + 2 *m²* + *m*)

and Σ¹ *Y* 0

(2) := *∅*, *UY₀*(2):= *D*(0*,*1*/*100), and of course, *φY*0(2):= *φ* = *h ◦ ψ*. Thus
the analyticity conditions for our holonomy bounds are satisfied. For the denominator rates, the previous calculation now modifies to

*♭*<u>1 · 0 + (3 + 5) · 2 + (7 + 9 + 11 + 13 +... + 33) · 4 1136</u> *τ* (b) = 2 =*,* (14.5.2) 17 289

and, from Figure14.5.1which reveals *ξ ∈* [1*.*7*,*1*.*78] to be contained by the mini- mizing interval, ( *m* ) *♯*<u>2</u> X *τ* (e) = 2 min *ξ ei*+ max *eiIξm*(*ξ*) *m ξ∈*[0*,m*] *i*=1 1*≤i≤m*

= min (2*/*17 2

) 9*ξ* + *Iξ* 17
(*ξ*) (14.5.3)
*ξ∈*[0*,*17]

2<u>78419</u> = (2*/*17) 9 *·* 7*/*4 + *I₇₁₇/*4(7*/*4) =*.* 242760

## Hence this time we obtain

*τ*(b; e) = *τ* *♭*

(b) + *τ* *♯*
(e)
1136 78419 1032659 (14.5.4) = + = = 4*.*2538*...,* 289 242760 242760

arriving at the number <u>1032659</u> 242760 in (A.6.2). We can once again conclude the proof by deriving a contradiction of the form *m <* 17. Just as in the proof of TheoremA, this can be done in a number of ways. For example: applying Theorem7.0.1, we obtain the upper bound *m ≤* 16*.*2 as computed in (A.6.2). □

15. Complements and further questions
We close our paper with a discussion on some further open problems naturally posed by our method. But first, we discuss more closely the relationship between some of our results and more established methods.

15.1. Comparison to the Siegel–Bombieri–Chudnovsky theory. TheoremC is an irrationality result in two parameters (subject to certain archimedean con- straints). In this section, we compare TheoremCto results previously available through the general arithmetic theory of special values of *G*-functions. We be- gin by recalling Siegel’s definition of a *G*-function, fixing for this purpose a field embedding Q*,→* C:
P*∞* *n* Definition 15.1.1 (*G*-function). A power series *f* (*x*) =*n*=0*anx ∈* QJ*x*K is a *G-function* if it satisfies the following two properties:

(1) *f* (*x*) is holonomic: it satisfies an ODE with coefficients in Q[*x*].
(2)Both *an*and the denominators of the *an*have moderate growth, namely, the common denominator of *a₀,...,an*grows at most exponentially in *n*, and the largest Galois conjugate *an*of *an∈* Q*,→* C grows as most expo- nentially in *n*. From condition (1), it follows that *f* (*x*) *∈ K*J*x*K for some number field *K/*Q.
As recalled in § 2.2, one expects ([FR17]) that for such an *f* (*x*), there should exist *A ∈* N*>*0, *b ∈* Q*>*0, and *σ ∈* N such that

*anA* *n*+1 [1*,...,bn*] *σ* *∈OK ∀n ∈* N*,* (15.1.2)

and moreover this is known unconditionally under the (conjecturally unnecessary) additional assumption that *f* (*x*) arises from geometry [And89, § V app.]. In any case, all the holonomic functions in our paper do have denominators subsumed by (15.1.2); they are manifestly *G*-functions. The basic paradigm of the arithmetic theory of *G*-functions is captured by the following theorem:

Theorem 15.1.3. *For any* Q(*x*)*-linearly independent set f₁,...,fh∈* QJ*x*K *of* *G-functions with* rational *coefficients, there is a constant N₀* = *N₀*(*f*)*, effectively* *computable from the minimal ODEs of all the fi, such that the set* *{n ∈* Z : the *fi*(1*/n*) are Q-linearly dependent or contain a divergent value*}*

*⊂* [*−N₀,N₀*]*.* (15.1.4)

This result was envisioned in Siegel’s 1929 paper [Zan14, § VII] and proved, in the degree of abstraction that we state here, by David and Gregory Chud- novsky [CC85a], after the groundbreaking works of Galoˇckin [Gal74] (who had to assume the ‘factorials canceling property’ that reflects in the global nilpotence of the integrable connection; a difficulty already noted by Siegel himself), and Bombieri [Bom81] (who proved a general adelic theorem under the similar and ulti- mately equivalent condition — but by far easier to check than Galoˇckin’s — that the linear differential system is ‘Fuchsian of arithmetic type’.) The Chudnovskys’ main result [CC85a, Theorem III], [DGS94, Theorem VIII.1.5], [And89, § VI], [DV01] was precisely the proof of the global nilpotence property for all irreducible ODEs that possess at least one *G*-series formal solution.

Remark 15.1.5. In line with the discussion in § 3.3.3, the quantitative results on Siegel’s program are, of course, stronger and more general than this quintessen- tial form extracted from the works of Galoˇckin, Bombieri, and the Chudnovskys. See Bombieri’s Main Theorem³⁹ in [Bom81, page 49], and [CC85a, Theorems I and II], [D`eb86, § 1.2 Th´eor`eme Principal], [And89, § VII] for other treatments with closely related results. A great picture of the pre-1997 state of the subject is in [PS98, ch. 5 § 7]. For a more recent survey we refer to [Riv19, § 5.6], as well as to [FR18] for further developments. Many of the standard relaxations, such as the admission of the apparently more general special arguments *√* *x* = *a/n ∈* Q with *|a/n| < c₁* exp *−c₂* log *n ·* log log*n*, can be subsumed into the form (15.1.4) upon making explicit the dependence of *N₀* on the differential operator follow- ing [Bom81]. But (15.1.4) is also a form that directly connects to integral points on affine algebraic curves, and also to our framework in particular cases § 15.2. We comment on the former connection in our next paragraph. While Bombieri’s general inequality is given in an adelic form over an arbitrary number field, the condition in Theorem15.1.3on rational coefficients is of a fun- damentally arithmetic nature, and it is crucial for the effectivity clause on *N₀*. If for instance in the *{f*<u>1</u>*,...,fh}* := *{*1*,f}* case one wants to handle algebraic number coefficients *f ∈* QJ*x*K like in Remark8.2.42, the Siegel–Shidlovsky-style proof logic in [CC85a, § 7] based on symmetric powers mandates that the hy- pothesis *f* <u>(x)</u> *∈/* Q(*x*) (non-rational functions) would need to be strengthened to *f* (*x*) *∈/* Q(*x*) (transcendental functions). And indeed, Siegel’s finiteness theo- rem on the integral points of non-rational affine algebraic curves has, to this day, not been resolved with an effective upper bound on the heights of the solutions⁴⁰, but it can be shown to be equivalent to the *f* (*x*) *∈* Q(*x*), *{f₁,...,fh}* = *{*1*,f}* case of the statement (15.1.4) *with the assumption f ∈* QJ*x*K (of rational coefficients) *relaxed to f ∈* QJ*x*K (coefficients from a number field). Hence, a statement such as (15.1.4) is a wide open question for the case of algebraic power series with co- efficients from a number field other than Q or an imaginary quadratic field. The rational coefficients case handled by Theorem15.1.3reduces, in the algebraic case of *f* (*x*) *∈* Q(*x*)*∩*QJ*x*K, to Bombieri’s extension [BG06, Theorem 9.6.6], [Bom83, § IV], [D`eb85] of the classical *Runge theorem*: an effective resolution in (*x,y*) *∈* Z *×* Q of an irreducible bivariate Diophantine equation *F* (*x,y*) = 0 over Q when the highest- order homogeneous part of *F* (*x,y*) is not proportional to a power of an irreducible polynomial over Q. (More intrinsically, under the *Runge splitting condition*: the “divisor at infinity” used to give meaning to the integral points problem does not consist of a single Galois orbit of algebraic points on the algebraic curve. As is apparent from the explicit form of Bombieri’s inequality [Bom81, page 49], the con- dition is arithmetic in nature and cannot be attained by extending to a number field; see [BG06, Equation (9.26)] for the general form of Runge’s condition over the ring *OK,S* of *S*-integers of a number field *K*.) *△*

39Noting Andr´e’s remark [And89, page 79] that a scalar coefficient ’2’ should be added in front of the summation over *ζ ∈* sing0(*L*) in the term *c*24in Bombieri’s Main Theorem. 40This is exactly the content of Hilbert’s Tenth problem for the case of Diophantine equations in two variables.

In these optics, our TheoremCmay be considered as an (*x,y*) = (1*/n,*1*/m*) special values analog for the particular *bivariate G*-function

*F* (*x,y*) := log(1 *− x*) log(1 *− y*)*.* (15.1.6)

At least some basic results [Gal74,Gal75,Gal96,Hat98,Lys18] of this type are, of course, contained by the single variable Theorem15.1.3, for instance one can evaluate the univariate *G*-function *f* (*x*) = log(1*−x*) log(1+*x*) at the point *x* = 1*/n*. Already on an example as simple as this, the threshold term *N₀* arising from the general theory is extremely big; it is estimated in [Hat98] to be on the order of *e¹⁷⁰* in this example. As far as we are aware, the record-lowest threshold on which the irrationality log(1 *−* 1*/n*) log(1 + 1*/n*) *∈/* Q has been proved is Lysov’s *n ≥* 33 in [Lys18], by explicit (special!) Hermite–Pad´e constructions. In this section, we investigate the scope of the general *G*-function methods on our TheoremC.

15.1.7. *The scope of the single variable theory.* To apply the single variable theory, we should treat *k* := *m − n* as a parameter, and consider the *G*-function
<u>x</u> *f* (*x*) := log(1 *− x*) log 1 *− ∈* QJ*x*K; *k* := *m − n ∈* Z*,* (15.1.8) 1 + *kx*

whose value at *x* = 1*/n* gives the desired product of two logarithms:

*f*(1*/n*) = log(1 *−* 1*/n*) log(1 *−* 1*/m*) = *F*(1*/n,*1*/m*)*.*

For notational simplicity alone, we shall only be concerned here with the irrational- ity of the product log(1 *−* 1*/n*) log(1 *−* 1*/m*), and not with its linear independence from the individual factors; this, of course, suffices for demonstrating the limita- tions of the general arithmetic theory of special values of *G*-functions. Thus we apply Theorem15.1.3with *{f₁,...,fh}* := *{*1*,f}*. Then we need to quantify the *N₀* = *N₀*(*k*) = *N₀*(*m − n*) in Theorem15.1.3as a function of *k*, that is essentially of the height of the linear ODE. We claim that log *N₀*(*k*) *≍* log *|k|* for the minimal ODE of the function *fk*, by any of methods from the references that we listed in Remark15.1.5on the general arith- metic *G*-function theory. 41 Given this claim, the condition that guarantees *f*(1*/n*) *∈/* Q from (15.1.4) becomes *|n| > |k|* *c* for some absolute constant *c ∈* R*>*0, that is the condition

*|*1 *− m/n| < |k/n| < |n|* 1*−*1*/c* *.*

This means that the cases of TheoremCthat were implicitly known through the general *G*-functions theory are all under a condition of the form

0 *< |*1 *− m/n|≪|n|* *−κ* *,* for some *κ ∈* (0*,*1)*,*

a condition necessary and sufficient for these general methods to apply; but a condition significantly stronger than our 0 *< |*1 *− m/n| <* 10 *−*6.

41We omit the details, but the enterprising reader can find them in the latex source code for this paper available on the arXiv.

15.1.9. *Multivariable G-function theory.* The arithmetic theory of multivariable *G*- functions is still in its infancy; we refer to [AB97] for the geometric foundations, and to [Nag97] (for dimension two) and [DV01] (for arbitrary dimension) for the generalizations of the Chudnovskys’ fundamental theorem. It seems likely that a two-dimensional version of Siegel’s approximating forms scheme § 3.3.1, as carried out by Bombieri in [Bom81], might combine with standard nonvanishing meth- ods [Dys47,Bom82] for Diophantine auxiliary constructions at a special point, to give the irrationality *f*(1*/n,*1*/m*) *∈/* Q of the specializations of a bivariate *G*- function *f* (*x,y*) *∈* QJ*x,y*K ∖ Q(*x,y*) at arguments of the form *x* = 1*/n,y* = 1*/m*, where *n,m ∈* Z ∖ *{*0*}* with log *|n|≫f*1 and log *|m|/* log *|n|≫f*1; to our knowl- edge, this kind of program has not as yet been worked out in the literature. The range *|*1*− m/n| <* 10
*−*6 that we obtained for (15.1.6) from the Ap´ery limits method is entirely orthogonal to this!

15.1.10. *Avenues from Hermite–Pad´e constructions.* As explained in §§ 3.3.7,3.3.13, our proof in § 14of TheoremCcan be conceptually linked to the Hermite–Pad´e approximants to the logarithm function, used with the Hadamard product con- struction § 14.1. While products of three or more logarithms appear unreachable by our method here (by the numerology *e³ >* 16), it could be worthwhile to at- tempt linear independence of more than a single pair of products of two logarithms, starting from the simultaneous Hermite–Pad´e approximation theory with several logarithms worked out explicitly in [RT86] and [DHKK22]. A more general scheme, such as we indicated on the most basic examples in § 3.3.3 and § 3.3.7, could be sought with forming the generating function of the special lin- ear forms obtained from evaluating a regular sequence of functional Hermite–Pad´e approximants to a basic function. Beukers [Beu81,Beu84], using polylogarithms, and Pr´evost [Pr´e96], having *ζ*(3*,*1 + 1*/y*) for the basic function to be evaluated at the points of the form *y* = 1*/n*, each were able to interpret the Ap´ery se- quences inside such a scheme. The former type was vastly generalized by Fischler and Rivoal [FR03]. It could be interesting to find a similar interpretation with simultaneous Hermite–Pad´e approximants for the simultaneous linear forms in *ζ*(2) and *L*(2*,χ−*3) that we exploited in § 11. We note however that such generating function procedures far from always give rise to *G*-functions, even if the starting function for the Hermite–Pad´e approximation is algebraic [BC97b]; for the Pr´evost type, some non-examples related to zeta values are in [PR21, § 8]. Two other subjects that we have omitted here (in part, for reasons of space) are applications to non-rational algebraic arguments for the two logarithms, as well as *p*-adic logarithms. Another reason for omitting the later application is that, in this paper, we have emphasized the archimedean place as special when it comes to overconvergence. In [CDT24], we plan to write our holonomicity bound in a more general Arakelov adelic form over a global field. Finally, speaking more broadly of holonomic explicit constructions by any method, we remark that in many of the more intricate ones in the literature — such as in Zudilin’s work [Zud14] on simultaneous approximation to *ζ*(2) and *ζ*(3), and in Brown and Zudilin’s work [BZ22] on *ζ*(5) — progress towards a not-yet-attained ir- rationality goal is measured by setting up a complex set of parameters to maximize

n o the *worthiness exponent* lim sup *−* <u>log |</u> log <u>η−</u> *q* <u>p/q|</u>. The latter is very far from faith- fully measuring worthiness as a potential for applying in our framework of rational holonomy bounds.

15.2. Integral holonomic modules. Although *N₀* in Theorem15.1.3is effective, it is a wide open⁴² problem to precisely (in principle) determine the left-hand side set in (15.1.4). Moreover, as we have seen with a case as simple as [Hat98], the bound on *N₀* hin the general property ( i
15.1.4) is, in practice, very big. Our findings with
the Q *x,* 1*−* <u>1</u> *x* -integrality refinements in §§ 2.7,2.8, see especially Remarks2.7.6 and2.8.2, seem to point towards a completely different approach to those of the cases of (15.1.4) whose holonomicity is recognized by Andr´e’s arithmetic criterion (Corollary2.6.1). Our inspiration for hoping to reverse the proof logic in Re- mark2.7.6for the purpose of applying to similar other potential linear independence setups — many of them unproved conjectures — stems from the ideas of B´ezivin and Robba [BR89] which they used for reproving the Hermite–Lindemann–Weierstrass theorem as an application of Bertrandias’s arithmetic rationality criterion [Ami75, Th´eor`eme 5.4.6] (see also [BBR90] for a historical dissection of that proof); and, ultimately, the refinement of those ideas at the hands of Andr´e [And00a,And00b] and Beukers [Beu06], using the Chudnovskys’s theorem and the Fourier–Laplace duality between *E*- and *G*-functions, to reprove (and further refine) the qualitative Siegel–Shidlovsky theorem on special values of *E*-functions. Let *∂* := *x ·* (*d/dx*) be the multiplicatively invariant derivation. Consider (for simplicity here) an *´etale⁴³* holomorphic mapping *φ* : D *→* C taking *φ*(0) = 0, and a vector b := (*b₁,...,br*) *∈* [0*, ∞*) *r* with *|φ* *′*

(0)*| > e* *b* 1 +*···*+*br*
. Consider the set *D* comprised of the formal power series of the shape X *∞* <u>x</u> *n* *f* (*x*) = *an*Q*r, an∈* Z *∀n ∈* N (15.2.1) *n*=0 *h*=1 [1*,...,bi· n*]

such that *φ* *∗* *f ∈ O*(D) is a holomorphic function on the disc. This is a module over the noncommutative ring Z[*x,∂*]: the derivation *∂* acts on the monomials by *∂*(*x* *n* ) = *nx* *n*, which preserves the integrality type in (15.2.1), while the chain rule with the ´etaleness of *φ* show that if *f* (*φ*(*z*)) is holomorphic, so also is <u>φ(z)</u>*′ ′* *′* (*f* (*φ*(*z*))) = *φ*(*z*)*f* (*φ*(*z*)) = (*∂f*)(*φ*(*z*))*.* *φ* (*z*) By construction, the Z[*x,∂*]-module *D* is embedded as a submodule of the ring QJ*x*K. Within this ambient ring, *D* contains the subring comprised of the *α ∈* ZJ*x*K with *φ* *∗* *α ∈O*(D). Let us denote this ring by *O*(*V*e), for reasons related to [BC22] and our Remark7.3.2, in which this ring is the ring of regular functions on the formal-analytic⁴⁴ arithmetic surface we denoted *V*e := *V*e(*φ*). Then *D* is a module over the ring *O*(*V*e). By Corollary2.6.1, the field of fractions Frac(*O*(*V*e)) is a finite

42Once again, the exception is the algebraic case *f* *i*

(*x*) *∈* Q(*x*) *∩* QJ*x*K, in which case a finite
computer search is at least in theory enough to finish off this problem in finite computational time. 43In other words: the derivative *φ′*is nowhere vanishing on D. 44If *φ* extends to a holomorphic function on some open neighborhood of the closed disc D, to match the convention in [BC22]. For applying the finiteness theorem [BC22, Theorem 9.1.1], this is not a restriction upon considering *φ*e(*z*) := *φ*((1 *− ε*)*z*) with an *ε >* 0 small enough to still have *|φ*e*′*(0)*| > eb₁*+*···*+*br≥* 1.

field extension of Q(*x*), and *D⊗O* (*V*

e)Frac(*O*(*V*
e)) is a finite-dimensional vector space
over that field. Since furthermore *D* is preserved by the derivation *∂*, there is a finite and Gal(Q*/*Q)-stable set of complex algebraic points Σ *⊂* Q*,→* C such that all elements of *D⊗O* (*V*

e)Frac(*O*(*V*
e)) (and, *a fortiori*, all elements of Frac(*O*(*V*e)))
continue analytically as *meromorphic* functions along all paths in C ∖ Σ. However, Bost and Charles proved a deeper finiteness theorem [BC22, Theo- rem 9.1.1]: the ring *O*(*V*e) is a finitely generated Z-algebra. Moreover, their proof leads in principle to an effective algorithm for listing a finite set of generating elements for this Z-algebra. On the other hand, as shown by Remark2.7.5on the example b = (1) and *φ*(*z*) = 4*z/*(1 + *z*) 2, where *O*(*V*e) = Z[*x,*1*/*(1 *− x*)], the *O*(*V*e)-module *D* is in general infinite. We hence tensor it with Q and con- sider *D*Q:= *D⊗*ZQ, which is a torsion-free module over *O*(*V*eQ) := *O*(*V*e) *⊗*ZQ. The latter⁴⁵ ring is a finitely generated Q-algebra but also, being of Krull dimen- sion one and integrally closed in its fraction field, it has the added simplicity of being a Dedekind domain. A module over a Dedekind domain is finite and torsion free if and only if it is locally free of finite rank, if and only if it is projective and *generically finite* (where the latter means the finite-dimensionality of the induced vector space over the field of fractions). The content of Theorem2.7.2is that, in the previous example of b = (1) and *φ*(*z*) = 4*z/*(1 +*z*) 2, the *O*(*V*eQ)-module *D*Qis free of rank 2 with basis *{*1*,*log(1 *− x*)*}*. However, the content of Remark2.7.4is that, in the slightly modified example b = (1 + 1*/*100) and *φ*(*z*) = 4*z/*(1 +*z*) 2 still having *O*(*V*e) = Z[*x,*1*/*(1 *− x*)] and *O*(*V*eQ) = Q[*x,*1*/*(1 *− x*)], the *O*(*V*eQ)-module *D*Qis infinite while the *O*(*V*eQ)[1*/x*]-module *D*Q[1*/x*] is once again free of rank 2 with basis *{*1*,*log(1 *− x*)*}*. Similar remarks apply to Theorem2.8.4. In line with these we could ask:

Question 15.2.2. *Can one effectively construct an h ∈O*(*V*e) ∖ *{*0*} so that:*

(*⋆*) *The module D*Q[1*/h*] *is locally free over the ring O*(*V*eQ)[1*/h*]?
*Are there natural verifiable conditions such that this holds even with h* = *x?*

As remarked above, the rings *O*(*V*eQ) and their localizations are Dedekind do- mains, and hence, since the *O*(*V*eQ)[1*/h*]-module *D*Q[1*/h*] is torsion-free and generi- cally finite, the local freeness in (*⋆*) is equivalent to the module being finite, and also to the module being projective. We will see why the insistence on effectivity is the important point for deriving irrationality proofs on *x* = 1*/n* special values of certain functions from the holonomic module *D*. The reason for such a connection is the same as with the Andr´e–Beukers (qualitative) refinement [And00a,And00b,Beu06] of the Siegel–Shidlovsky theorem being ultimately derived from a commutative al- gebra statement formally similar to (*⋆*):

Fact 15.2.3. *The ring of* E *⊂* QJ*x*K *of E-functions with rational coefficients gen-* *erates over the Laurent polynomial ring* Q[*x,x* *−*1] *an infinite free* Q[*x,x* *−*1]*-module* E[1*/x*] = E *⊗*Q[*x*]Q[*x,x* *−*1]*.*

See [Beu06, Theorem 1.5] for the statement⁴⁶ and [Beu06, proof of Cor. 2.2] for the mechanism. The inversion of *x* here is also necessary, just as we saw with (*⋆*) on

45This is a definition in our *ad hoc* notation here, which does not occur in [Bos20] or [BC22]. 46A theorem of Kaplansky, see [Bos20, § 4.1.2], states that over a Dedekind domain any module which is projective and countably generated, but is not finitely generated, is a free module. Hence

the example b = (1 + 1*/*100) and *φ*(*z*) = 4*z/*(1 +*z*) 2. In the setting of *E*-functions, take *{*(*d/dx*) *j* *{*(*e* *x* *−* 1)*/x}* : *j ∈* N*}* as an example. This set generates an infinite Q[*x*]-module which localizes to a rank 2 free Q[*x,x* *−*1]-module with basis *{*1*,e* *x* *}*. The special role of *x* = 0 in the Andr´e– Beukers theory reflects the presence of transcendental *E*-functions like *f* (*x*) = *e* *x*

whose minimal ODE does not have 0 for singularity, but yet the special value *f*(0) = 1 *∈* Q is rational. There is a similar formal mechanism to [BR89,And00b,Beu06] for deriving linear independence proofs if Question15.2.2has a positive answer. Suppose *h ∈* *O*(*V*e) ∖ *{*0*}* is such that the localized *O*(*V*eQ)[1*/h*]-module *D*Q[1*/h*] is locally free. Assume now additionally that, as in § 2.9, there is a contractible open neighborhood 0 *∈* Ω *⊂* D to which *φ* restricts as a univalent map, and such that *φ* *−*1

(Σ) *⊂*
Ω. Consider <u>f</u> (*x*) *∈ D*Qand a finite, Gal(Q*/*Q)-stable set of complex algebraic points *Sf⊂* Q*,→* C containing Σ, such that *f* (*x*) continues *holomorphically* along all paths in C ∖*Sf*. Assume furthermore that those various analytic continuations end up taking on at least two distinct values at the point *x* = 1*/n*. Now suppose *n ∈* Z ∖ *{*0*}* obeys the following restrictions:

(1) *φ* *−*1 (1*/n*) *⊂* Ω;
(2)1*/n /∈ Sf*;
(3)All analytic continuations of the element *h* in C¹ ∖ Σ take nonzero values at the point 1*/n*.
*Then the special⁴⁷ value f*(1*/n*) *satisfies an irrationality property as in* (15.1.4)*:* *either f*(1*/n*) *∈/* Q*, or else f*(1*/n*) *is divergent.* The point is formally the same as in [Beu06]. There is a non-zero polyno- mial *Qf∈* Z[*x*] ∖ *{*0*}* such that *{Qf*= 0*}* = *Sf*and *Qf*(*x*)*f* (*x*) continues *holo-* *morphically* along all paths in C ∖ Σ. If *f*(1*/n*) = *p/q* were rational, the local univalence property (1) in our setup from § 2.9would apply to the function

*f* e(*x*) := *Q* *f*(*x*) *∈* QJ*x*K*,* <u>f (x) − f(1/n)</u> 1 *− nx* with Σ¹ := *{s ∈* Σ : *φ* *−*1

(*s*) = *∅}* and Σ⁰ := *{*1*/n}∪* (Σ ∖ Σ¹) and Σ of Proposi-
tion2.9.3augmented by Σ *∪{*1*/n}*, to derive that n o *∂* *j* *f* e(*x*) *∈D* Q*,* for all *j ∈* N*.* (15.2.4)

The assumptions (*⋆*), (2), and (3) imply that the functions (15.2.4) generate a finite C(*x*)-module, as well as a finite CJ₁ *−* <u>1</u> *nx* K-module. Hence *L*(*f*e) = 0 for some nonzero linear differential operator *L* over C(*x*) which is non-singular at the point *x* = 1*/n*. But this conflicts with our condition that *f*e has some analytic continuation *F*e, necessarily also a solution of the ODE *L*(*F*e) = 0, such that *x* = 1*/n* is a meromorphic pole of *F*e(*x*).

the Q[*x,x−*1]-freeness of E[1*/x*] reduces to the freeness of all its finitely generated Q[*x,x−*1]- submodules, that is to [Beu06, Theorem 1.5]. 47This is meant as QJ *x*K series evaluated at *x* = 1*/n*; hence the usual dichotomy with “either irrational or divergent.” We can, however, say here the more precise conclusion of irrationality of the value *f*(1*/n*) *∈* C, well-defined by analytic continuation from *x* = 0 staying within the univa- lent leaf Ω *⊃{*0*,*1*/n}*. An inclusion into a Ball–Rivoal framework of special values beyond the disc of convergence for certain *G*-functions has been recently achieved by Fischler and Rivoal [FR21].

This puts some prize on constructing an element *h ∈O*(*V*e)∖*{*0*}* for the finiteness property (*⋆*) in Question15.2.2. As a simple example, if *h* = 1 or even just *h* = *x* (analogously to the Andr´e–Beukers Fact15.2.3and the discussion preceding it) is admissible for the bivalent map *φ*(*z*) = 8(*z* + *z³*)*/*(1 + *z*) 4 of Basic Remark2.11.1 and the [1*,...,n*] 2 denominator type (b = (1*,*1)), that by itself would suffice — in lieu of the full Conjecture2.8.1in that context, which could be more difficult — to embed Remark2.8.2into the above discussion, and conclude at one stroke the irrationalities Li₂(1*/n*) *∈/* Q for the remaining values *n ∈ {−*4*, −*3*, −*2*,*2*,*3*,*4*,*5*}*. Indeed, on this example, an easy computation (see, for example, [Rob68]) gives *O*(*V*e) = Z [*x,*1*/*(1 *− x*)] with Σ = *{*0*,*1*, ∞}*, and for Ω we can take any open neighborhood of (*−*1*,*1) in D that is small enough to have *φ* *−*1 (*φ*(Ω)) = Ω.

15.3. Quantitative aspects of linear independence. As is usual⁴⁸ in transcen- dental number theory, our linear independence proofs in this paper can in principle by promoted to quantitative lower bounds on the linear forms in the relevant pe- riods. In this case, however, the transition is not straightforward and requires a substantial amount of added work that we decided to not engage with in the present paper. The discussion in § 3.3.3points to a first methodological clue for making such a transition. We plan to turn to this in a future work.
15.4. The structure ring. It would be interesting to clarify the scope of arith- metic characterization theorems of the kind of Theorem2.7.2(on log *x*) and The- orem2.8.4(on log² *x*), and of the more precise Conjecture2.8.1on the [1*,...,n*]
2

layer *G*-functions on P¹ ∖ *{*0*,*1*, ∞}*. One could for example ask how much of the multiple polylogarithm ring § 10.3may be captured in arithmetic algebraization terms. The following question falls short of our methodology:

Question 15.4.1. *Consider H to be the* Q(*x*)*-vector space generated by func-* *tions f*(*x*) *of the form* X *∞* <u>x</u> *n* *f* (*x*) = *an* 3 *∈* QJ*x*K*, an∈* Z *∀n ∈* N (15.4.2) *n*=0 [1*,...,n*]

*arising from G-functions of geometric origin on* P¹ ∖ *{*0*,*1*, ∞}. Is H finite dimen-* *sional?*

The universal map *φ* : D *→* C∖*{*1*}* taking *φ*(0) = 0 and satisfying *φ* *−*1

(0) = *{*0*}*
is *λ*. Since 16 *< e* *τ* = *e³*, our methods have nothing directly to say about Question15.4.1; we do not even have a guess as to what the answer might be. (To contrast, for the denominator types — for example — [1*,...,n*] 2 [1*,...,n/*2] Q₈ or*k*=1[1*,...,n/k*], Corollary2.6.1proves that the corresponding *G*-functions on P¹ ∖ *{*0*,*1*, ∞}* form a finite-dimensional space, although it is probably quite difficult to determine these spaces, even conjecturally.) We emphasize that the problem does not necessarily become any easier even when *τ* = 0; one can ask for which *α ∈* Q the Q(*x*)-vector space generated by *algebraic* power series *f* (*x*) in ZJ*x*K on P¹∖ *{*0*,α, ∞}* is infinite. This space is finite when *α >* 1*/*16, and infinite when *α* = 1*/*16, where one can construct such functions by writing modular functions with integer coefficients (on congruence subgroups) in terms of *x* = *λ/*16. The main result of [CDT21] was to show that all such *f* (*x*)

48 *Except* for Andr´e’s *transcendance sans transcendance* [And00a,And00b] applying the arith- metic theory of *G*-functions to recover the Siegel–Shidlovsky theorem on *E*-functions.

arise in this way. But as soon as *α <* 1*/*16, we have no methods to understand this problem, or even to determine whether there exists a single non-rational function in *H*. One can, however, leverage the *α* = 1*/*16 example to show that for certain templates with *τ >* 0, the space of *G*-functions is infinite dimensional.

Proposition 15.4.3. *Let H denote the* Q(*x*)*-vector space generated by functions f*(*x*) *of the form* X *∞* <u>x</u> *n* *f* (*x*) = *an* 2 *∈* QJ*x*K*, an∈* Z *∀n ∈* N (15.4.4) *n*=0 [1*,...,*2*n*]

*arising from G-functions of geometric origin on* P¹ ∖ *{*0*,*1*, ∞}. Then H is infinite* *dimensional.*

*Proof.* Let *g*(*q*) *∈* ZJ*q*K be a modular function on *X₀*(*N*) which is holomorphic away from the cusps. Then, writing *f* (*q*) as a function of *x* = *λ/*16, we find that

## g(x) ∈ ZJxK

is an algebraic function on P¹ ∖ *{*0*,*1*/*16*, ∞}*, and the space of such *g*(*x*) is infinite dimensional over Q(*x*) (by taking larger and larger *N*). Now let

111 <u>x</u> X <u>x</u> *n* *h*(*x*) =3*F₂*; = 2 *.* 1*/*2 1*/*2 162*n* *n* The function *h*(*x*) has denominator type *τ* = [1*,*2*,*3*,...,*2*n*] 2 and is a *G*-function of geometric origin over P¹ ∖ *{*0*,*16*, ∞}*. Now the Hadamard products

## f (x) = g(x) ⋆h(x)

lie in *H* and also generate an infinite dimensional space over Q(*x*). □

Note that the numerology in this case corresponds to *e⁴ >* 16.

15.5. Algorithmic Questions. Given an ODE of geometric origin, one can gen- erally always give a bound on the denominator type. However, determining the precise growth of the denominators appears to be difficult in general. Two en- lightening examples can be given as follows. In [Coo12], the following example is considered. Let
Y *∞* <u>(1 − q⁷</u> *n* <u>)</u> 4 *x* = *q* *n* *,* *n*=1 (1 *− q*)

which is a Hauptmodul for *X₀*(7). There is a corresponding uniformizer for *X₀*(7) +

as follows: <u>x</u> *y* = 2 *.* 1 + 13*x* + 49*x* If we now take the weight 2 Eisenstein series <u>7E₂(τ) − E₂(7τ)</u>2 3 4 *E* = = 1 + 4*q* + 12*q* + 16*q* + 28*q* +*...* 1 *−* 7 and then write it in terms of *y*, we get an order three ODE without singularities on P¹ ∖ *{*0*,*1*/*27*, −*1*, ∞}*, given explicitly by *LHA*(*x*) = 0 with

2<u>d³</u>2<u>d²</u> *L* = *x* (1 + *x*)(*−*1 + 27*x*) 3 + 3*x*(*−*1 + 39*x* + 54*x*) 2 *dx dx* 2<u>d</u> + (*−*1 + 86*x* + 186*x*) + 4(1 + 6*x*)*.* *dx*

If one considers the non-homogenous version *LH*(*x*) = *−*1, then there exists a holomorphic solution *H*(*x*) which is overconvergent beyond the cusp 1*/*27. This solution is of modular origin, namely, there exists a weight 4 modular form whose triple (Eichler) integral gives rise to *H*(*x*)*/HA*(*x*) written in terms of the pa- rameter *q*. What is unusual about this example is that the weight four form is meromorphic rather than holomorphic; it has the form *h/E* for the unique Hecke eigenform *h ∈ S₆*(Γ₀(7)*,*Q), and so *h/E* has poles away from the cusps. But perhaps more surprisingly, the form P *h/E* is *magnetic* in the sense of [BZ19]; that is, if *h/E* = *anq* *n* then *n|an*for all *n*. As a consequence, the holomor- phic solution *H*(*x*), which from all appearances (and in light of the three in- tegrations required to construct *H*(*x*)) one should expect to have denominator type *τ* = [1*,*2*,...,n*] 3, actually has denominator type *τ* = [1*,*2*,...,n*] 2. This is not at all apparent from the ODE, and it is not clear whether there is an algo- rithm to compute this *a priori*. As a curious consequence, it also means that the irrationality of the Ap´ery limit associated to Cooper’s sequence is amenable to our methods; however, since the corresponding constant appears to be *π²/*42, we have not pursued this! The second example which highlights the difficulty in computing denominator P types is as follows. Associated to Ramanujan’s modular form ∆ = *τ* (*n*)*q* *n*, one can write down an ODE with a non-homogeneous solution corresponding to P the Eichler integral *τ* (*n*)*n* *−*11 *q* *n*. One expects that the denominator type of the resulting function will be [1*,*2*,...,n*] 11. If one can prove that it is *not* of the form *A* *n* [1*,*2*,...,n*] 10, however, then one would have proven that there exist infinitely many ordinary primes for ∆, a somewhat notorious open problem.

15.6. The Gelfond–Schnirelman topic. Recall the numerology of the very basic special case of Theorem2.7.10on which we based our arithmetic characterization of the logarithm: the slit plane domain Ω := C ∖ [1*, ∞*) has conformal mapping radius *ρ*(Ω*,*0) = 4 with Riemann map *φ*(*z*) = 4P*z/*(1 + *z*)
2, and it admits the *∞ n* transcendental analytic function log(1 *− x*) = *−n*=1*x /n* whose denominator type can be expressed into the form (2.7.8) with *r* = 1 and *b₁* = 1. We have (2*/*3) log 4 = 0*.*924196*...* for the right-hand side of (2.7.9) in this example. This broaches another popular topic that was considered [Chu83a, § II], [FW08, pages 493–494], presumably for its methodological relevance, by several of the cre- ators of the arithmetic theory of *G*-functions that we described in § 15.1. This is the old idea of Gelfond and Schnirelman who observed in 1936 that some prime counting lower bound *π*(*X*) *>* (log 2)*X/* log*X* for all *X ≫* 1 follows at one stroke just by re- *−n* R₁ 2 *n* marking upon the pointwise *≤* 4 integrand in [1*,...,*2*n*+1] 0 (*t − t*) *dt ∈* N*>*0. Using the functional bad approximability property § 3.3.7of log(1*− x*) (the normal- ity of the Hermite–Pad´e table), the use of the prime number theorem in the proof of Theorem2.7.2can be turned around to devise a Gelfond–Schnirelman style el- R*X* ementary proof of the integrated prime counting function estimate 1 *ψ*(*t*)*dt >* (4*/*3) log 2 *· X²/*2, for all sufficiently big *X*. The coefficient here is slightly better than Chebyshev’s log 2 1*/*2 3 1*/*3 5 1*/*5 30 *−*1*/*30 = 0*.*921292*...*, and now the point is that this proof is not really new: it is an isomorphic argument to Bombieri, Nair,

and Chudnovsky’s opening estimates which they got from using the discriminant⁴⁹ polynomial in the multivariable method; see [Chu83a, page 94], and note that the Cauchy determinant from the proof of [Nai82, Theorem 1] is none other than the Hankel determinant of the function log(1 *− x*) as applied to our Remark1.2.5. As the logic of the prime number theorem can be reversed in every single one of our arithmetic holonomy bounds, one cannot help but be curious about the denomina- tor arithmetic in “asymptotic near-misses” of our holonomy bounds.

15.7. A historical note and acknowledgments. We originally conceived of our new approach to irrationality in 2020, starting with an easy proof of the irra- tionality of the 2-adic avatar of *ζ*(5) (which now we finally exposit in a companion paper [CDT24]), and even during that year we realized with the help of [Zag09] that the method could apply in principle to *L*(2*,χ−*3). However, at the time, the holonomy bounds that we could prove following [And89, § VIII] were totally in- sufficient, as explained in § 2. Our first serious improvements — such as (2.2.3) — over Andr´e’s holonomy bound (supTlog *|φ|*) */*(log *|φ*
*′*

(0)*|− τ*) were still insuffi-
cient for this rather (as it seemed back then!) elusive application, but we found them nonetheless to carry a certain asymptotic precision which was the key to the proof [CDT21] of the unbounded denominators conjecture (the case *τ* = 0 of alge- braic functions). The paper [BC22] cites [CDT21] as a significant influence. In turn, [BC22], which implicitly already has the bound (2.2.5), has clearly been a crucial inspiration for our present paper, and (in part) it was by trying to synthesize our ideas with those of [BC22] that lead to the optimal holonomy bounds here. The whole § 8.1is due to Fedja Nazarov. We are grateful to him for explain- ing to us the precise analytic comparison between the Bost–Charles integral and the rearrangement integral. Remark6.0.16is based on a discussion with Samuel Goodman. In addition, we would like to thank a number of people for conversations through- out the past four years on ideas related to this paper, including Yves Andr´e, Jean- Benoˆıt Bost, Alin Bostan, Fran¸cois Charles, David and Gregory Chudnovsky, Tom Hutchcroft, Javier Fr´esan, Lars K¨uhne, Peter Sarnak, Umberto Zannier, Wadim Zudilin.

## Appendix A. Choosing a contour

Recall (9.0.1) the function *h* defined as follows:

Y *∞* <u>λ</u>*n* 24<u>∆(2τ)</u>2*πiτ* *h* := *λ* + = *−*256*q* (1 + *q*) = *−*256 *·, q* = *e.* (A.0.1) *λ −* 1 *n*=1 ∆(*τ*)

For any biholomorphic map *ψ* : D *→* Ω *⊂* D with *ψ*(0) = 0, let *φ* = *h*(*ψ*(*x*)). Our task is to choose a function *ψ* for which:

(1)The image of *ψ* inside D avoids all preimages of the point *−*1*/*72 under *h* except for the one preimage 0*.*0000541*... ∈* R. (This is the only preimage on the real line.) 49In Bombieri’s case, this inquiry led to the re-discovery of the Selberg integral and, bearing
with this for the true mathematical fruit, the historic proof of the Dyson–Mehta conjecture along with cases of the Macdonald conjectures. This is the story recounted in [FW08, §§ 1.2, 1.3].

(2)The quantity (compare equation (7.0.3))
ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) <u>T2</u> (A.0.2) log*|*256*ψ′*(0)*|− τ*(b; e)

is as small as possible, for a certain explicit constant 16603 27 191 *τ*(b; e) = = +*.* 3920 80 49 Here log *|ψ* *′*

(0)*|* is the conformal radius of Ω. The friction here is that we want the
denominator of (A.0.2) to be large, and so Ω *⊂* D to be large; at the same time, the function *h*(*z*) has asymptotic growth

<u>1</u> log *|h*(*z*)*|∼* 2 2 2*π q* (1 *−|z|*)

as *z* varies in a straight line from 0 to the cusp *e²* *πiα* where *α* = *p/q* and *q* is odd. (All of this follows easily from the fact that *h* is a modular function of level Γ₀(2).) In order to choose Ω, it is instructive first to examine the topography of *h*. The shaded region in FigureA.0.3indicates the *|z|≤* 1 for which *|h*(*z*)*|≥ e²⁰*, the level sets *|h*(*z*)*| ∈ {*1*,e⁴,e⁸,e¹²,e¹⁶}*, and then finally level sets *|h*(*z*) + 1*/*72*|* = 1*/*200 around the preimages of *−*1*/*72. (The two types of level sets can be distinguished by whether any connected component has a subsequence tending towards the boundary or not.) The basic idea for constructing a Ω is to choose a circle centered at the origin with radius avoiding the preimages of *−*1*/*72 in the vicinity of *z* = *±i*, and then to (approximately) remove from Ω the following:

(1)The intersection of this circle with a horoball near *z* = 1.
(2)Slits from this circle to the remaining preimages of *−*1*/*72 along the (ap- proximate) horoball in the vicinity of *z* = *−*1.
The Riemann mapping theorem guarantees the existence of a *ψ*(*x*) for any such region Ω. However, we additionally want to choose *ψ*(*x*) in an explicit form as follows in order to be able to rigorously estimate (A.0.2). Thus in practice we choose simple explicit functions which approximate this region. The construction of Ω is very much bespoke, and it is completely unclear (to us!) how to actu- ally minimize (A.0.2) over all Ω, except to say from our experience that we be- lieve our construction is not a long way from being optimal. Our ultimate choice of Ω is displayed in FigureA.4.5(which also has a more detailed topographic map of log *|h*(*z*)*|*).

A.1. Preliminaries on Lunes. Let *D*(*c,R*) denote the disc of radius *R* centered at *c*. Fix *c >* 1, and consider the map
<u>(c² + 1) + (c² − 1)z</u> *f* (*z,c*) = *z ·* 2 2 *.* (*c −* 1) + (*c* + 1)*z*

This map has the following property; it is a conformal map from the lune *L*(*c*) consisting of <u>c² + 1 2c</u> *L*(*c*) := D ∖ D *∩ D −* 2 *,* 2 *c −* 1 *c −* 1 to the unit disc sending *z* = 0 to 0. That is, the unit disc minus the intersection of two discs which intersect at *|z|* = 1 at right angles. (This guarantees the existence

Figure A.0.3. The shaded region consists of *|z|≤* 1 with *|h*(*z*)*|≥* *e²⁰* near the cusps *z* = *e²* *πip/q* with *q* odd. The other curves are the level sets *|h*(*z*)*| ∈ {*1*,e⁴,e⁸,e¹²e¹⁶}*, as well as the level sets *|h*(*z*) + 1*/*72*|* = 1*/*200 around the preimages of *−*1*/*72. The connected components of the former level sets are distinguished from the latter by containing subsequences converging to the boundary.

of an explicit and elementary conformal map). The “innermost” point of the right circle is the point *c²* + 1 2*c c −* 1

|2 c − 1 − f (z p|= −. c + 1 1, and the region L (c) has an explicit inverse map as follows:|
|---|---|
|(1 +|2 2 c²) (1 + z) − 16 c² z|
|2 2(c − c) is c² − 1|1)|

*−* 2 + *c −* 1 In the limit *c →∞*, this point tends to) tends to the entire disc, and *f* (*z*) tends to *z*. The function 2 2 <u>z(1 + c) − 1 − c +</u> *h*(*z,c*) =*,* (A.1.1)

and hence the conformal radius of *L*(

2 *.* (A.1.2) *c* + 1

A.2. Gobbles. We do not use the contours of this section in the proofs of Theo- remsAorC, having replaced them by a combination of lunes with the slits consid- ered in § A.3below. However, they are used in the proof of Theorem2.8.4in § 6.8. Moreover, preliminary versions of our argument did employ them, and they do pro- vide convenient contours on which to provide benchmarks for other examples, and are also more flexible than our somewhat custom use of slits.

Suppose we wish to remove *two* symmetrically opposite discs, not necessarily of equal sizes. There is no easily expressible simple conformal map in this case. However, as a first approximation, we can first remove one disc, and then remove the other. We define Gob(*z,e,f*) := *h*(*−h*(*z,f*)*,e*)*.*

Using equation (A.1.1), it has a somewhat messy but completely explicit form.

Definition A.2.1. The *gobble* inside D with parameters *r ∈* (0*,*1], *e ∈* (1*, ∞*], and *f ∈* (1*, ∞*] is the image of D = *D*(0*,*1) under the map

Gob(*r,e,f*) : D *→* C*, z 7→ r ·* Gob(*z,e,f*)*.*

One key property is that, for a wide range of parameters, the gobble is visually indistinguishable from the complement in *D*(0*,*1) of two discs, while at the same time being much more explicit and thus easier to compute with. From the explicit formula, we easily obtain:

Lemma A.2.2. *The conformal radius of* Gob(*r,e,f*)(D) *centered at z* = 0 *is equal* *to* <u>(e² − 1)(f² − 1)</u> *r ·* 2 2 *.* (*e* + 1)(*f* + 1)

A.3. Slits. For a real number *r ∈* (0*,*1), a conformal isomorphism
*≃* (D*,*0) *−→* (D ∖ (*−*1*, −r*]*,*0)

is given by the function Slit(*z,r*) defined by the following formula: 2 2 2 2 p <u>(r + 1) − 2(r − 1) z + (r + 1) z + (1 + r)(−1 + z) (1 + r)</u>2<u>− 2(1 − 6r + r²)z + (1 + r)</u>2<u>z²</u> 8*rz* 4*r* 8*r*(1 *− r*) 2 24(1 *− r*) 2 *r*(3 *−* 14*r* + 3*r²*)3 = 2 *z* + 4 *z* + 6 *z* +*... .* (1 + *r*) (1 + *r*) (1 + *r*) (A.3.1) In particular, the conformal radius of D ∖ (*−*1*, −r*] at the origin is equal to

*′*<u>4r</u> *|*Slit (0*,r*)*|* = 2 *.* (A.3.2) (1 + *r*)

We include a sketch of the derivation of the map (A.3.1). The starting point is to remark that the rational transformation

*z 7→ z/*(1 + *z*) 2 *,*

0*7→* 0; *−*1*7→∞*; 1*7→* 1*/*4; *−r 7→−r/*(1 *− r*) 2 *,* *√* <u>1 − 2z + 1 − 4z</u> with inverse *z 7→,* 2*z* takes our slit disc D∖(*−*1*, −r*] conformally isomorphically onto the *z 7→* 1*/z* image of P¹ ∖ *−*(1 *− r*) 2 */r,*4. Now a line segment [*A,B*] *⊂* R has transfinite diameter ([*∞*]*-capacitance*) equal to a quarter of its length. This already proves the formula (A.3.2) on the conformal size, for the complement in P¹ = C *∪{∞}* of a contractible compact *K ⊂* C is a topological disc whose Riemann mapping radius from *∞* is equal to the reciprocal of the transfinite diameter of *K*. For the actual Riemann map (A.3.1), we continue further by observing that the inverse Riemann

map from *∞* for a segment complement P¹ ∖ [*A,B*] in the Riemann sphere is given by a square root function: 1 *≃* p P ∖ [*A,B*] *−→* H*, z 7→ i* (*z − A*)*/*(*z − B*)*, ∞7→ i,*

<u>A + Bz²</u> with inverse *z 7→* 2 *, i 7→∞.* 1 + *z* *≃* Following this through by the Cayley transform *z 7→* (*z − i*)*/*(*z* + *i*)*,* H *−→* D*,* whose inversion is *z 7→ i* (1 +*z*)*/*(1 *− z*)*,* we arrive at the composed Riemann map (A.3.1).

A.4. Combining multiple slits and lunes. Suppose we wish to remove *four* slits and, additionally, a lune. There is no easily expressible simple conformal map in this case. However, both the conformal maps in (A.1.1) and (A.3.1) have the property that they are well–approximated by the identity map *z 7→ z* for “most” points in the circle (namely, the points away from the lune and the slits, respectively). Thus one very primitive way to construct such maps is simply to *compose* these maps in succession. To this end, we consider the following function: *G*(*z*) := *−R·h −e²*
*πiθ*1 *·* Slit *e²* *πiθ*2 *·* Slit *e²* *πiθ*3 Slit *e²* *πiθ*4 *·* Slit (*z, r₁*)*, r₂, r₃, r₄, c.*

We fix the first parameter *R* = 77*/*100 to ensure that the initial circle only contains preimages of *−*1*/*72 in the horoball around *−*1, and indeed that there are only 4 such preimages that we need to exclude. We also fix the lune parameter *c* = 75*/*10 which measures the (approximate) horoball we remove near *z* = 1. The angle parameters *θi*allow us to “line up” the slits so that they include these preimages, and the length parameters *ri*allow us to minimize the lengths of these slits so they do not go beyond the preimages we wish to exclude. The final choice of parameters is as follows: <u>77 75</u> *R* =*, c* =*,* 100 10 91 6188 55515 772 *r₁* =*, r₂* =*, r₃* =*, r₄* =*,* (A.4.1) 100 10000 100000 1000 7977 11543 3525 783 *θ₁* =*, θ₂* =*, θ₃* =*, θ₄* = *−.* 100000 100000 100000 10000 These parameters are chosen from an *ad hoc* computation making the ends of the slits as close to the four parameters as possible. Since it is not possible (numerically) to choose these parameters so that the bad preimages lie exactly on these slits, we finally define <u>995</u> *ψ*(*z*) = *G · z.* (A.4.2) 1000 By restricting to this open disc, we are removing not simply (curved) slits but open regions, which enables one to easily prove that the bad preimages are excluded. It is simple enough to compute that the conformal radius of *ψ*(*z*) (using (A.1.2) and (A.3.2)) and it is equal to

2 Y4 *′*995 *c −* 1 4*ri* *|ψ* (0)*|* = *·R·* 2 *·* 2 1000 *c* + 1 *i*=1 (1 + *ri*) (A.4.3) <u>5448339453535586608000000000</u> = = 0*.*6292232680*...* 8658833407565631122430056127 Q*∞* *n* 24 Recall that *h* : D *→* C is given by *−*256*qn*=1(1 + *q*) with *q ∈* D. The parameters *ri*and *θi*are chosen above to ensure that the following holds:

Lemma A.4.4. *The map φ* := *h ◦ ψ* : D *→* C *has a unique preimage of −*1*/*72*.*

*Proof.* There is a preimage with *x* = 0*.*0000541829*...*. But one can determine (to
any precision) the other preimages by passing back to H and then the preimages are obtained by the action of Γ₀(2). The preimages in the region (approximating a horoball) near *z* = *±i* have absolute value at least <u>77</u>

0*.*782767*... > R* =*.*
100 The closest other preimages lie near the horoball at *z* = *−*1; but the precise choice of the parameters *ri*and *θi*ensure that they lie outside image of *ψ* as can be confirmed by a simple numerical computation. □

The contour *ψ*(T) is drawn in FigureA.4.5. The asymmetry is due to our using four successive compositions of single slit maps, rather than having all four slits taken out at once.

Figure A.4.5. The image of *|z|* = 1 under *ψ*(*z*) together with preimages of *−*1*/*72 under *h* : D *→* C, together with level sets for log *|h|* at values in an arithmetic progression; the color scheme transitions between yellow for large positive values of log *|h*(*z*)*|* and blue for large negative values.

Remark A.4.6. Our choice of constants reflects merely the principle of finding an example “which works” rather than is the most aesthetically pleasing. There is no doubt some scope for improvement but since it is not necessary we have not tried to optimize these choices — we expect improvements in either respect would anyway be quite modest. *△*

A.5. A contour for the *L*(2*,χ−*3) problem. With our specific choice of *ψ*(*z*) as in DefinitionA.4.2, we now define
*φ*(*z*) = *h*(*ψ*(*z*))*,*

which is uniformly continuous on D, and which is explicit enough as to be amenable to rigorous numerical estimates. We then finally obtain the estimate ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) = 11*.*844*...* T² and thus (A.0.2) is bounded above by

<u>11.845</u>
= 13*.*9938*.... <* 14*.*
5448339453535586608000000000 27 191 log 256 *· −* + 8658833407565631122430056127 80 49 (A.5.1)

Remark A.5.2 (Bounds without integrations). Even with all our improvements, the best bound we could achieve before integrations, for either TheoremsAorC, was also above 9; we give some of the numerics now. Consider the following basic application of Theorem2.5.1. We consider the functions *Ai*(*x*) for *i* = 1*,...,*9 in the P¹ ∖ *{*0*,*1*, ∞}* domain. (Here the first five functions are given explicitly
in § 10, and the four functions *A₆*(*x*)*,...,A₉*(*x*) correspond to *B₆*(*z*)*,...,B₉*(*z*) via
the transformations of that section. Note that these last four functions only exist if there is a Q-linear relation between our three periods.) Consider Theorem2.5.1 for t 0 1 1 1 1 1 1 1 1 b :=*,* 0 0 1 1 1 1 1 1 1 hence *σ₁* = 0*, σ₂* = 1; *σ₃* = *···* = *σ₉* = 2*,*

and <u>1 · 0 + 3 · 1 + (5 + 7 + 9 + 11 + 13 + 15 + 17) · 2 157</u> *τ*(b) = =*.* 81 81 As explained in Remark9.0.20, if we use the same contour as given in Defini- tionA.4.2except pulled back to the *X*(2) domain, both the integral and the con- formal radius terms are doubled. Equivalently, they remain the same and the *τ* term is halved. Hence the corresponding bound we obtain in this case is:

<u>11.844...</u>
= 9*.*833*... <* 10*.* (A.5.3)

5*.*081*... −* 2 *·* 157*/*81
which comes close but is not a contradiction because this term is not less than 9. While this can be refined slightly (using the Bost–Charles integral and modifying the contour), it seems unlikely that one may reach a direct contradiction by our methods without involving added integrations; see Examples7.4.9and7.5.9. *△*

A.6. A contour for the logarithm problem. We could literally use the same contour as above to complete the proof of TheoremC, except with a somewhat worse constant. Following the arguments of Section14.4, it would suffice to find the *ε* such that the image of *φ* above excludes the regions where *z* is not too small and *h*(*z*) lies in *D*(0*,ε²/*16) and also where *h*(*z*) lies outside *D*(0*,ε*
*−*1 ). This leads to a choice of *ε* somewhere between 10 and 10. However, a compromise between

optimizing over various conformal maps and using the same map as above is just to write down simple lunes: If we take

<u>3 23</u> *ψ*(*z*) = *− h z,* 4 10

of conformal radius 1287*/*2516, then the image of *ψ*(*z*) avoids all the required discs as well as the regions where *|h*(*z*)*| ≥* 10 6 and *|h*(*z*)*| ≤* 10 *−*12 2 *−*4 (except for the preimages near *z* = 0). In this case, we obtain the bound ZZ log *|φ*(*z*) *− φ*(*w*)*| µ*Haar(*z*)*µ*Haar(*w*) *∼* 9*.*963*... <* 10*,* (A.6.1) T² and we have the very easy bound

<u>10</u> = 16*.*103*... <* 17 (A.6.2) <u>1287 1032659</u> log 256 *· −* 2516 242760

which we use for the proof of TheoremCin § 14.5. In comparison, we may also estimate the rearrangement integral Z1 2*t ·* (log *|φ*(*e²* *πit* )*|*) *∗* *dt ∼* 9*.*972*...* (A.6.3) 0 which also suffices to prove TheoremC, this time via Theorem6.0.2with only the trivial partition of [0*,m*]. A graph of the image of *ψ*(*z*) together with the regions where *|h|≥* 10 6 and *|h|≤* 10 *−*12 2 *−*4 is given in FigureA.6.4

## Appendix B. A dynamic box principle

In this appendix we give a short new proof of the basic holonomy bound

<u>2T (φ)</u> *m ≤* *′* *,* (B.0.1) log *|φ* (0)*|− b₁ −···− br*

under the condition of the positive denominator, for a Q(*x*)-linearly independent set of formal functions <u>f₁</u>*,...,fm∈* QJ*x*K of the types (2.6.2) and such that *φ*; *φ* *∗* *f₁,...,φ* *∗* *f* *m∈ M*<u>(</u>D) are simultaneously meromorphic on a neighborhood of the closed unit disc D. Here, Z X +<u>1</u> *T* (*φ*) := log *|φ| µ*Haar+ log (B.0.2) T *ρ∈*D*ρ* poles of *φ*

is the *Nevanlinna characteristic* of the meromorphic mapping *φ* (the meromorphic poles being taken with their multiplicities). This is based on the idea of Perelli and Zannier [PZ84] with a dynamic box prin- ciple such as they formulate with their Lemma 1 of *loc.cit*. It may be considered as a more elementary form of Bost’s technique in § 7, to which it is both an in- troduction and an alternative, and to our companion paper [CDT24], where these ideas are pursued further. We divide the proof into three steps according to the dissection in § 2.12.

Figure A.6.4. The image of *|z|* = 1 together with the images of the level sets *|z|* = *k/*10 and arg(*z*) = 2*πk/*32 for integers *k*, together with the regions with *|h|≥* 10 6 and *|h| <* 10 *−*12 2 *−*4 (dis- tinguished by the angle of the shading)

B.1. Evaluation module. Suppose we have a Q(*x*)-linearly independent set of functions *f₁*(*x*)*,...,fm*(*x*) *∈* QJ*x*K of the type (2.6.2) such that *φ*(*z*) *∈* CJ*z*K, as well as each power series *fi*(*φ*(*z*)) *∈* CJ*z*K, are germs of meromorphic functions on a neighborhood of the closed unit complex disc *|z|≤* 1. (Having this slightly bigger disc is no loss of generality upon replacing *φ*(*z*) by *φ*(*ρz*) for some *ρ <* 1 still having *ρ|φ* *′*
(0)*| > e* *b* 1 +*...*+*br*
.) We introduce two positive integer parameters *D* and *T*, and we consider the collection    *D*X*−*1  *ID*(*T*) := (*Q₁,...,Qm*) *∈* Z[*x*] : *Qi*(*x*) = *ci,jx* *j* *, ci,j∈* [0*,T*) *∩* Z*,*   *j*=0 (B.1.1) of cardinality #*ID* = *T* *mD* *.* (B.1.2)

By the assumed Q(*x*)-linear independence of the *m* formal power series *fi*(*x*) *∈* QJ*x*K, the Z-module *evaluation map*

X *m* *ψD*: Z[*x*] *⊕* deg *m<D* *,→* QJ*x*K*,* (*Q₁,...,Qm*) *7→ Qi*(*x*)*fi*(*x*) *∈* QJ*x*K (B.1.3) *i*=1 is *injective*. Hence, the image

## OD := ψD(ID) ⊂ QJxK

## under this map also has cardinality

#*OD* = #*ID* = *T* *mD* *.* (B.1.4)

In the free Z-module (B.1.3) of rank *mD*, we define the *vanishing filtration jumps*

(*n*) *−*1 *n −*1 *n*+1 *r* *D*:= dimQ*ψD*(*x* QJ*x*K) *⊗* Q *ψDx* QJ*x*K *⊗* Q*.* (B.1.5)
They are in *{*0*,*1*}*, because the linear injective map *ψD*induces a linear injection

*ψD* *−*1 (*x* *n* QJ*x*K) *⊗* Q *ψD* *−*1 *x* *n*+1 QJ*x*K *⊗* Q*,→ x* *n* QJ*x*K *x* *n*+1 QJ*x*K *∼*= Q *· x* *n*

into a one-dimensional Q-vector space. On the other hand, we have X *∞*

(*n*) *r* *D*= dimQ*ψD*
*−*1 QJ*x*K = *mD.* (B.1.6) *n*=0 Hence there is a size-*mD* set of possible *x* = 0 vanishing orders ( *m* !) X *n ∈* N : *∃*(*Q₁,...,Qm*) *∈* Z[*x*] *⊕* deg *m<D* *,* ord*x*=0*Qi*(*x*)*fi*(*x*) = *n* *i*=1 (B.1.7)

= 0 *≤ u*(1) *< u*(2) *< ··· < u*(*mD*)

for our auxiliary functions. They depend only on the module (B.1.3) — in other words, on *f₁,...,fm*and the parameter *D*, — but not on the parameter *T*, which remains free to select in the following. (The parameter *T* will be taken to be any sufficiently big integer in dependence of the filtration jumps (B.1.7).)

This fulfills step (i) of § 2.12.

B.2. Box principle. For step(ii), we measure up the tendency of the Taylor series of the auxiliary function *F* (*x*) to depend recursively on its string of initial coefficients under the critical condition *|φ*
*′*

(0)*| > e* *b* 1 +*...*+*br*
. Q*mD* We can upper-estimate the output cardinality #*OD* by a product*p*=1*γp*, where *γp*is an upper estimate on the largest possible number of distinct P *x* *u*(*p*) coefficients *∞ k* *βu*(*p*)*∈* Q in any set of output functions *F* (*x*) =*k*=0*βkx* that share a common string (*β₀,β₁,...,βu*(*p*)*−*1) for their preceding coefficients:

*∀*(*β₀,...,βu*(*p*)*−*1) *∈* Q *u*(*p*) *,*   X*m u*(X*p*)*−*1 # *β ∈* Q : *∃*(*Q₁,...,Qm*) *∈ID, Qi*(*x*)*fi*(*x*) *− βkx* *k*  *i*=1 *k*=0 )

= *βx* *u*(*p*) + *O x* *u*(*p*)+1 *≤ γu*(*p*)

At this point, the integrality condition (2.6.2) is used to remark that all such rational numbers *β ∈* Q belong in fact to a Z-module given by the requisite denominators type: <u>1</u> *β ∈* Z*.*
[1*,...,b₁u*(*p*)] *···* [1*,...,bru*(*p*)]
Hence, if *Ap∈* R *>*0 is such that any two such coefficients *β* differ by some real number in [*−Ap,Ap*], then we can take

*γp*:= 1 + 2*Ap·*[1*,...,b₁u*(*p*)] *···* [1*,...,bru*(*p*)] = 1 +*Ap· e*
(*b*1 +*...*+*br*)*u*(*p*)+*o*(*u*(*p*))+*O*(1)

(B.2.1)

as a total bound on the output possibilities of *βu*(*p*)given (*β₀,...,βu*(*p*)*−*1). This step emulates the dynamic box principle of Perelli and Zannier [PZ84, § 2 Lemma 1].

B.3. Diophantine analysis of the lowest order coefficient. The bound for *Ap* comes analytically from using the simultaneous meromorphic uniformization map *φ*. Consider *φ* = *v/u* any representation of *φ* as the quotient of two convergent power series *u* and *v* on D such that *u*(0) = 1. Let *h* be a convergent power series on D such that *h*(0) = 1 and *hfi*is holomorphic for each *i* = 1*,...,m*. Let us write *n* := *u*(*p*) for the following. Any two output functions *F₁*(*x*) and *F₂*(*x*) as above whose *x* = 0 Taylor series coincide up to *O*(*x*
*n* ), and whose respective *x* *n* coefficients are *β*

(1) and *β*
(2), will have *V* (*z*) := *h*(*z*)*u*(*z*)
*D* *·* (*F₁*(*φ*(*z*)) *− F₂*(*φ*(*z*)))

holomorphic (convergent) on a neighborhood of the closed unit disc D, and with leading order term *φ* *′*

(0) *n* (*β*
(1) *− β*
(2) )*z* *n* + *O*(*z*
*n*+1 ) expressible as a *|z|* = 1 contour integral by Cauchy’s formula: Z *′ n* (1) (2)<u>V (z)</u> *φ* (0) (*β − β*) = *n*+1 *µ*Haar*.* (B.3.1) T*z* Estimating by the supremum of the integrand, we can take for our *Ap*the upper bound on the bottom row of

*β*

(1) *− β*
(2) *≤|φ* *′*
(0)*|* *−n* *·* sup *|V |* T
*D* *≤|φ* *′*

(0)*|* *−u*(*p*) *· T* sup max (*|u|, |v|*) *· mD ·* sup *|h · φ*
*∗* *f* *i* *|* =: *Ap,* T T (B.3.2) used with *n* := *u*(*p*). Q*mD* *mD* We get for the*p*=1*γp*output possibilities the upper estimate *T* = #*OD*

*mD* Y( *≤* 1 + *T* exp *−* log *|φ* *′*

(0)*|− b₁ −···− br*+ *o*(1) *u*(*p*)
*p*=1 !)

+ *D* sup log max(*|u|, |v|*) + log*D* + *Om,h*(1)*.* T

At this point, we look at the last inequality asymptotically in *T → ∞*, or more concretely, we select a *T* so big that all *mD* factors of the product are *≥* 2. Using the trivial inequality 1 + *x ≤* 2*x* for *x ≥* 1 and canceling the common ensuing *T* *mD*

from both sides, we get (after taking the logarithm)

X *mD* *−* log *|φ* *′*

(0)*|− b₁ −···− br*(1 *− o*(1)) *u*(*p*) + *mD²* sup log max(*|u|, |v|*) + *O*(*D*log*D*)
*p*=1 T

## ≥−mD log 2 − Om,h(D).

As 0 *≤ u*(*p*) *< u*(2) *< ··· < u*(*mD*) are a strictly increasing sequence of nonnegative integers, we have X *mD mD*X*−*1 *mD* *u*(*p*) *≥ n* =*.* (B.3.3) *p*=1 *n*=0

We derive *mD′* 2 (1*−o*(1)) log *|φ* (0)*|−b₁−···−br≤ mD* sup log max(*|u|, |v|*)+*Om,h,*1(*D*)*,* 2T (B.3.4) which in the *D →∞* asymptotic filters down to the *arithmetic holonomy bound*

<u>2 supTlog max(|u|, |v|)</u> *m ≤* *′* *.* (B.3.5) log *|φ* (0)*|− b₁ −···− br*

This is true for any meromorphic quotient representation *φ* = *v/u* with *u*(0) = 1. A well-known lemma of Nevanlinna (cf. [Nev70, § VII.1.4] or [Gol69, § VII.5]), based on the canonical Blaschke products and the canonical decomposition log = log + *−*log *−* in the Poisson–Jensen formula, constructs *on the open disc* D a quotient representation *φ* = *v/u* with *u*(0) = 1 and with both supD*|u|* and supD*|v|* bounded by exp (*T* (*φ*)). Dilating the radius a little bit, we get for any *ε >* 0 a quotient representation *φ* = *v/u*, now on some neighborhood of the closed disc D as required in the above analysis, with supT*|u|* and supT*|v|* bounded by exp (*T* (*φ*) + *ε*). This concludes the proof of the bound (B.0.1). □

References

[AB95]Ahmad Abbes and Thierry Bouche, *Th´eor`eme de Hilbert-Samuel “arithm´etique”*, Ann. Inst. Fourier (Grenoble) 45 (1995), no. 2, 375–401.98 [AB97]Yves Andr´e and Francesco Baldassarri, *Geometric theory of G-functions*, Arithmetic geometry (Cortona, 1994), Sympos. Math., vol. XXXVII, Cambridge Univ. Press, Cambridge, 1997, pp. 1–22.192 [Ada87]Colin C. Adams, *The noncompact hyperbolic* 3*-manifold of minimal volume*, Proc. Amer. Math. Soc. 100 (1987), no. 4, 601–606.4 [Ami75]Yvette Amice, *Les nombres p-adiques*, Collection SUP: “Le Math´ematicien”, vol. 14, Presses Universitaires de France, Paris, 1975, Pr´eface de Ch. Pisot.7,193 [And89]Yves Andr´e, *G-Functions and Geometry*, Aspects of Mathematics, no. E13, Friedr. Vieweg Sohn, Braunschweig, 1989.7,12,17,37,52,53,189,190,199 [And96], *G-fonctions et transcendance*, J. Reine Angew. Math. 476 (1996), 95–125. 12 [And00a], *S´eries Gevrey de type arithm´etique. I. Th´eor`emes de puret´e et de dualit´e*, Ann. of Math. (2) 151 (2000), no. 2, 705–740.193,194,196 [And00b], *S´eries Gevrey de type arithm´etique. II. Transcendance sans transcendance*, Ann. of Math. (2) 151 (2000), no. 2, 741–756.193,194,195,196 [And04], *Sur la conjecture des p-courbures de Grothendieck–Katz et un probl`eme de* *Dwork*, Geometric Aspects of Dwork Theory, vol. I, de Gruyter, Berlin, 2004, pp. 55–

112.7,12,52
[Ang1919]Aurel Angelesco, *Sur deux extensions des fractions continues alg´ebriques*, Comptes Rendues Hebdomadaires des S´eances de l’Acad´emie des Sciences 18 (1919), 262–263. 51 [Ape79]Roger Apery, *Irrationalit´e de ζ*2 *et ζ*3, Ast´erisque (1979), no. 61, 11–13, Luminy Conference on Arithmetic.3,18 [AR79]Krishna Alladi and Michael L. Robinson, *On certain irrational values of the logarithm*, Number theory, Carbondale 1979 (Proc. Southern Illinois Conf., Southern Illinois Univ., Carbondale, Ill., 1979), Lecture Notes in Math., vol. 751, Springer, Berlin, 1979, pp. 1–9.174 [AR80], *Legendre polynomials and irrationality*, J. Reine Angew. Math. 318 (1980), 137–155.57,174 [AZ90]Gert Almkvist and Doron Zeilberger, *The method of differentiating under the integral* *sign*, J. Symbolic Comput. 10 (1990), no. 6, 571–591. *√* 163 [Bak64]Alan Baker, *Rational approximations to* 3 2 *and other algebraic numbers*, Quart. J. Math. Oxford Ser. (2) 15 (1964), 375–383.56

[Bak22], *Transcendental number theory*, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 2022, With an introduction by David Masser, Reprint of the 1975 original.174 [BB85]Daniel Bertrand and Frits Beukers, *Equations diff´erentielles lin´eaires et majorations ´* *de multiplicit´es*, Ann. Sci. Ecole Norm. Sup. (4) ´ 18 (1985), no. 1, 181–192.38,52 [BB98]Jonathan M. Borwein and Peter B. Borwein, *Pi and the AGM*, Canadian Mathemati- cal Society Series of Monographs and Advanced Texts, vol. 4, John Wiley & Sons, Inc., New York, 1998, A study in analytic number theory and computational complexity, Reprint of the 1987 original, A Wiley-Interscience Publication.30 [BBR90]Frits Beukers, Jean-Paul B´ezivin, and Philippe Robba, *An alternative proof of the* *Lindemann-Weierstrass theorem*, Amer. Math. Monthly 97 (1990), no. 3, 193–197. 193 [BC97a]Enrico Bombieri and Paula B. Cohen, *Effective Diophantine approximation on* G*m.* *II*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 24 (1997), no. 2, 205–225.54 [BC97b], *Siegel’s lemma, Pad´e approximations and Jacobians*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), no. 1-2, 155–178, With an appendix by Umberto Zannier, Dedicated to Ennio De Giorgi.35,192 [BC22]Jean-Benoˆıt Bost and Fran¸cois Charles, *Projective and formal-analytic arithmetic* *surfaces*, 2022, https://arxiv.org/abs/2206.14242v2.10,11,13,14,15,17,31,44, 45,54,68,71,89,90,91,93,97,98,99,100,107,126,127,131,134,135,193,194, 199 [BCY04]Daniel Bertrand, Vladimir Chirskii, and Johan Yebbou, *Effective estimates for global* *relations on Euler-type series*, Ann. Fac. Sci. Toulouse Math. (6) 13 (2004), no. 2, 241–260.38,52 [Ber99]Daniel Bertrand, *On Andr´e’s proof of the Siegel–Shidlovsky theorem*, Colloque Franco- Japonais: Th´eorie des Nombres Transcendants (Tokyo, 1998), Sem. Math. Sci., vol. 27, Keio Univ., Yokohama, 1999, pp. 51–63.38 [Ber12], *Le th´eor`eme de Siegel–Shidlovsky revisit´e*, Number theory, analysis and ge- ometry, Springer, New York, 2012, pp. 51–67.38,52 [Beu79]Frits Beukers, *A note on the irrationality of ζ*(2) *and ζ*(3), Bull. London Math. Soc. 11 (1979), no. 3, 268–272.162 [Beu81], *Pad´e-approximations in number theory*, Pad´e approximation and its ap- plications, Amsterdam 1980 (Amsterdam, 1980), Lecture Notes in Math., vol. 888, Springer, Berlin-New York, 1981, pp. 90–99.192 [Beu84], *The values of polylogarithms*, Topics in classical number theory, Vol. I, II (Bu- dapest, 1981), Colloq. Math. Soc. J´anos Bolyai, vol. 34, North-Holland, Amsterdam, 1984, pp. 219–228.192 [Beu87], *Irrationality proofs using modular forms*, Ast´erisque (1987), no. 147-148, 271–283, 345, Journ´ees arithm´etiques de Besan¸con (Besan¸con, 1985).19,159,161, 162 [Beu06], *A refined version of the Siegel–Shidlovskii theorem*, Ann. of Math. (2) 163 (2006), no. 1, 369–379.193,194,195 [BG06]Enrico Bombieri and Walter Gubler, *Heights in Diophantine Geometry*, Cambridge New Mathematical Monographs, no. 4, Cambridge University Press, 2006.7,23,35, 60,75,76,78,91,182,190 [BGMN05]Franck Barthe, Olivier Gu´edon, Shahar Mendelson, and Assaf Naor, *A probabilistic* *approach to the geometry of the lpn-ball*, Ann. Probab. 33 (2005), no. 2, 480–513.59 [BGS94]Jean-Benoˆıt Bost, Henri Gillet, and Christophe Soul´e, *Heights of projective varieties* *and positive Green forms*, J. Amer. Math. Soc. 7 (1994), no. 4, 903–1027.4,137 [Bin16]Gal Binyamini, *Multiplicity estimates: a Morse-theoretic approach*, Duke Math. J. 165 (2016), no. 1, 95–128.53 [BLM13]St´ephane Boucheron, G´abor Lugosi, and Pascal Massart, *Concentration inequalities*, Oxford University Press, Oxford, 2013, A nonasymptotic theory of independence, With a foreword by Michel Ledoux.61 [BM80]W. Dale Brownawell and David W. Masser, *Multiplicity estimates for analytic func-* *tions. II*, Duke Math. J. 47 (1980), no. 2, 273–295.53 p [BM83]Enrico Bombieri and Julia Mueller, *On effective measures of irrationality for* *r* *a/b* *and related numbers*, J. Reine Angew. Math. 342 (1983), 173–196.54

[Bom81]Enrico Bombieri, *On G-functions*, Recent progress in analytic number theory, Vol. 2 (Durham, 1979), Academic Press, London-New York, 1981, pp. 1–67.57,189,190, 192 [Bom82], *On the Thue–Siegel–Dyson theorem*, Acta Math. 148 (1982), 255–296.54, 192 [Bom83], *On Weil’s “th´eor`eme de d´ecomposition”*, Amer. J. Math. 105 (1983), no. 2, 295–308.190 [Bom93], *Effective Diophantine approximation on* G*m*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 20 (1993), no. 1, 61–89.54 [Bor1914] Emile Borel, ´ *Introduction g´eom´etrique `a quelques th´eories physiques*, 1914.59 [Bos99]Jean-Benoˆıt Bost, *Potential theory and Lefschetz theorems for arithmetic surfaces*, Ann. Sci. Ecole Norm. Sup. (4) ´ 32 (1999), no. 2, 241–312.98,131 [Bos01], *Algebraic leaves of algebraic foliations over number fields*, Publ. Math. Inst. Hautes Etudes Sci. (2001), no. 93, 161–221. ´ 44,94,96,97,132,133,134 [Bos04], *Germs of analytic varieties in algebraic varieties: canonical metrics and* *arithmetic algebraization theorems*, Geometric aspects of Dwork theory. Vol. I, Walter de Gruyter, Berlin, 2004, pp. 371–418.44,132 [Bos20], *Theta invariants of Euclidean lattices and infinite-dimensional Hermit-* *ian vector bundles over arithmetic curves*, Progress in Mathematics, vol. 334, Birkh¨auser/Springer, 2020.13,44,45,90,94,97,98,100,105,134,136,194 [Boy98]David W. Boyd, *Mahler’s measure and special values of L-functions*, Experiment. Math. 7 (1998), no. 1, 37–82.31 [BR89]Jean-Paul B´ezivin and Philippe Robba, *A new p-adic method for proving irrationality* *and transcendence results*, Ann. of Math. (2) 129 (1989), no. 1, 151–160.193,195 [BR01]Keith Ball and Tanguy Rivoal, *Irrationalit´e d’une infinit´e de valeurs de la fonction* *zˆeta aux entiers impairs*, Invent. Math. 146 (2001), no. 1, 193–207.5,51 [BV89]Jean-Michel Bismut and Eric Vasserot, ´ *The asymptotics of the Ray–Singer analytic* *torsion associated with high powers of a positive line bundle*, Comm. Math. Phys. 125 (1989), no. 2, 355–367.98 [BZ19]David Broadhurst and Wadim Zudilin, *A magnetic double integral*, J. Aust. Math. Soc. 107 (2019), no. 1, 9–25.198 [BZ20]Fran¸cois Brunault and Wadim Zudilin, *Many variations of Mahler measures—a last-* *ing symphony*, Australian Mathematical Society Lecture Series, vol. 28, Cambridge University Press, Cambridge, 2020.4 [BZ22]Francis Brown and Wadim Zudilin, *On cellular rational approximations to ζ*(5), 2022, https://arxiv.org/abs/2210.03391v2.192 [Car54]Constantin Carath´eodory, *Theory of Functions of a Complex Variable. Vol. 2*, Chelsea Publishing Co., New York, 1954, Translated by F. Steinhardt.24,152 [Cat1882]Eug`ene Charles Catalan, *Recherches sur la constante G, et sur les int´egrales* *eul´eriennes*, M´emoires de l’Acad´emie Imp´eriale des Sciences de St. P´etersbourg Tome XXXI (1882), 55 p.154 [CC83]David V. Chudnovsky and Gregory V. Chudnovsky, *Rational approximations to solu-* *tions of linear differential equations*, Proc. Nat. Acad. Sci. U.S.A. 80 (1983), no. 16, 5158–5162.38,53,54 [CC85a], *Applications of Pad´e approximations to Diophantine inequalities in values* *of G-functions*, Number theory (New York, 1983–84), Lecture Notes in Math., vol. 1135, Springer, Berlin, 1985, pp. 9–51.52,53,57,189,190 [CC85b], *Applications of Pad´e approximations to the Grothendieck conjecture on linear* *differential equations*, Number theory (New York, 1983–84), Lecture Notes in Math., vol. 1135, Springer, Berlin, 1985, pp. 52–100.37 [CC85c], *Pad´e approximations and Diophantine geometry*, Proc. Nat. Acad. Sci.

U.S.A. 82 (1985), no. 8, 2212–2216.37
[CDT21]Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, *The unbounded denominators* *conjecture*, 2021, https://arxiv.org/abs/2109.09040.7,8,9,11,12,13,14,15,38, 40,42,43,44,60,62,66,69,70,71,72,74,77,78,79,80,81,103,133,134,196,199 [CDT24], *Arithmetic holonomy bounds and the irrationality of the* 2*-adic ζ*(5), 2024. 13,67,71,94,127,192,199,206

[Che09]Huayi Chen, *Maximal slope of tensor product of Hermitian vector bundles*, J. Alge- braic Geom. 18 (2009), no. 3, 575–603.96 [Chu79]Gregory V. Chudnovsky, *Formules d’Hermite pour les approximants de Pad´e de log-* *arithmes et de fonctions binˆomes, et mesures d’irrationalit´e*, C. R. Acad. Sci. Paris S´er. A-B 288 (1979), no. 21, A965–A967.35,51,56,174,175 [Chu80], *Rational and Pad´e approximations to solutions of linear differential equations* *and the monodromy theory*, Complex analysis, microlocal calculus and relativistic quantum theory (Proc. Internat. Colloq., Centre Phys., Les Houches, 1979), Lecture Notes in Phys., vol. 126, Springer, Berlin-New York, 1980, pp. 136–169.38,52 [Chu83a], *Number theoretic applications of polynomials with rational coefficients defined* *by extremality conditions*, Arithmetic and geometry, Vol. I, Progr. Math., vol. 35, Birkh¨auser Boston, Boston, MA, 1983, pp. 61–105.51,198,199 [Chu83b], *On the method of Thue–Siegel*, Ann. of Math. (2) 117 (1983), no. 2, 325–382. 35,50,51,56,175 [Chu05]Wenchang Chu, *Harmonic number identities and Hermite–Pad´e approximations to* *the logarithm function*, J. Approx. Theory 137 (2005), no. 1, 42–56.57 [Coh78]Henri Cohen, *D´emonstration de l’irrationalit´e de ζ*(3) *(d’apr`es R. Ap´ery)*, S´eminaire de th´eorie des nombres de Grenoble 6 (1977–78), VI.1–9.3,18 [Coo12]Shaun Cooper, *Sporadic sequences, modular forms and new series for* 1*/π*, Ramanu- jan J. 29 (2012), no. 1-3, 163–183.197 [D`eb85]Pierre D`ebes, *Quelques remarques sur un article de Bombieri concernant le th´eor`eme* *de d´ecomposition de Weil*, Amer. J. Math. 107 (1985), no. 1, 39–44.190 [D`eb86], *G-fonctions et th´eor`eme d’irreductibilit´e de Hilbert*, Acta Arith. 47 (1986), no. 4, 371–402.37,190 [Den50]Jacques Deny, *Les potentiels d’´energie finie*, Acta Math. 82 (1950), 107–183.125 [DF87]Persi Diaconis and David Freedman, *A dozen de Finetti-style results in search of a* *theory*, Ann. Inst. H. Poincar´e Probab. Statist. 23 (1987), no. 2, 397–423.59 [DGS94]Bernard Dwork, Giovanni Gerotto, and Francis J. Sullivan, *An introduction to G-* *functions*, Annals of Mathematics Studies, vol. 133, Princeton University Press, Princeton, NJ, 1994.8,18,52,53,57,189 [DHKK22]Sinnou David, Noriko Hirata-Kohno, and Makoto Kawashima, *Linear forms in poly-* *logarithms*, Ann. Sc. Norm. Super. Pisa Cl. Sci. XXIII (2022), no. 5, 1447–1490. 192 [Dir1837]Peter Gustav Lejeune Dirichlet, *Beweis des Satzes, dass jede unbegrenzte arith-* *metische Progression, deren erstes Glied und Differenz ganze Zahlen ohne gemein-* *schaftlichen Factor sind, unendlich viele Primzahlen enth¨alt*, 1837.3 [dlVP49]Charles-Jean de la Vall´ee-Poussin, *Le potentiel logarithmique — balayage et* *repr´esentation conforme*, 1949.126 [DT97]Michael Drmota and Robert F. Tichy, *Sequences, discrepancies and applications*, Lec- ture Notes in Mathematics, vol. 1651, Springer-Verlag, Berlin, 1997.60 [DV01]Lucia Di Vizio, *Sur la th´eorie g´eom´etrique des G-fonctions. Le th´eor`eme de Chud-* *novsky `a plusieurs variables*, Math. Ann. 319 (2001), no. 1, 181–213.52,189,192 [Dwo99]Bernard M. Dwork, *On the size of differential modules*, Duke Math. J. 96 (1999), no. 2, 225–239. [Dys47]Freeman John Dyson, *The approximation to algebraic numbers by rationals*, Acta Math. 79 (1947), 225–240.192 [DZ14]Simon Dauguet and Wadim Zudilin, *On simultaneous diophantine approximations to* *ζ*(2) *and ζ*(3), J. Number Theory 145 (2014), 362–387.85 [Ell06]Richard S. Ellis, *Entropy, large deviations, and statistical mechanics*, Classics in Mathematics, Springer-Verlag, Berlin, 2006, Reprint of the 1985 original.61,94 [Eul1735]Leonhard Euler, *De summis serierum reciprocarum*, 1735.3 [Fis04]St´ephane Fischler, *Irrationalit´e de valeurs de zˆeta (d’apr`es Ap´ery, Rivoal,...)*, Ast´erisque (2004), no. 294, vii, 27–62.51 [FPLL11a]Ulises Fidalgo Prieto and Guillermo Tom´as L´opez-Lagomasino, *Nikishin systems are* *perfect*, Constructive Approximation 34 (2011), no. 3, 297–356.51 [FPLL11b], *Nikishin systems are perfect. The case of unbounded and touching supports*,

J. Approx. Theory 163 (2011), no. 6, 779–811.51

[FR03]St´ephane Fischler and Tanguy Rivoal, *Approximants de Pad´e et s´eries hy-* *perg´eom´etriques ´equilibr´ees*, J. Math. Pures Appl. (9) 82 (2003), no. 10, 1369–1394. 51,192 [FR17], *On the denominators of the Taylor coefficients of G-functions*, Kyushu J. Math. 71 (2017), no. 2, 287–298.12,189 [FR18], *Rational approximation to values of G-functions, and their expansions in* *integer bases*, Manuscripta Math. 155 (2018), no. 3-4, 579–595.190 [FR21], *Linear independence of values of G-functions, II: outside the disk of conver-* *gence*, Ann. Math. Qu´e. 45 (2021), no. 1, 53–93.195 [Fug60]Bent Fuglede, *The logarithmic potential in higher dimensions*, Mat.-Fys. Medd. Danske Vid. Selsk. 33 (1960), no. 1, 14.125,126 [FW94]Gerd Faltings and Gisbert W¨ustholz, *Diophantine approximations on projective* *spaces*, Invent. Math. 116 (1994), no. 1-3, 109–138.60 [FW08]Peter J. Forrester and S. Ole Warnaar, *The importance of the Selberg integral*, Bull. Amer. Math. Soc. (N.S.) 45 (2008), no. 4, 489–534.198,199 [Gal74]Alexander Ivanovich Galoˇckin, *Lower bounds of polynomials in the values of a certain* *class of analytic functions*, Mat. Sb. (N.S.) 95(137) (1974), 396–417, 471.189,191 [Gal75], *Lower bounds of linear forms of the values of certain G-functions*, Mat. Zametki 18 (1975), no. 4, 541–552.191 [Gal96], *Lower bounds for linear forms of values of G-functions*, Vestnik Moskov. Univ. Ser. I Mat. Mekh. (1996), no. 3, 23–29, 91, in Russian.191 [Gol69]Gennady Mikhailovich Goluzin, *Geometric Theory of Functions of a Complex Vari-* *able*, Translations of Mathematical Monographs, Vol. 26, American Mathematical Society, Providence, R.I., 1969.210 [Gro07]Misha Gromov, *Metric structures for Riemannian and non-Riemannian spaces*, Eng- lish ed., Modern Birkh¨auser Classics, Birkh¨auser Boston, Inc., Boston, MA, 2007, Based on the 1981 French original, With appendices by M. Katz, P. Pansu and S. Semmes, Translated from the French by Sean Michael Bates.59 [GS92]Henri Gillet and Christophe Soul´e, *An arithmetic Riemann-Roch theorem*, Invent. Math. 110 (1992), no. 3, 473–543.98 [Had1899]Jacques Hadamard, *Th´eor`eme sur les s´eries enti`eres*, Acta Math. 22 (1899), no. 1, 55–63.176,178 [Hat93]Masayoshi Hata, *Rational approximations to the dilogarithm*, Trans. Amer. Math. Soc. 336 (1993), no. 1, 363–387.25 [Hat98], *The irrationality of* log(1 + 1*/q*) log(1 *−* 1*/q*), Trans. Amer. Math. Soc. 350 (1998), no. 6, 2311–2327.191,193 [Her1874]Charles Hermite, *Sur la fonction exponentielle*, 1874.4,35,50,55 [Her1893], *Sur la g´en´eralisation des fractions continues alg´ebriques*, Annali di Matem- atica, 2es´erie, XXI (1893), 289–308, Extrait d’une lettre `a M. Pincherle.35,50 [Her1917], *Oeuvres*, 1917. [Hil62]Einar Hille, *Analytic function theory. Vol. II*, Introductions to Higher Mathematics, Ginn and Company, Boston, Mass.-New York-Toronto, 1962.125 [Hoe63]Wassily Hoeffding, *Probability inequalities for sums of bounded random variables*, J. Amer. Statist. Assoc. 58 (1963), 13–30.61 [HPHP11]Khodabakhsh Hessami Pilehrood and Tatiana Hessami Pilehrood, *Bivariate identities* *for values of the Hurwitz zeta function and supercongruences*, Electron. J. Combin. 18 (2011), no. 2, Paper 35, 30.3 [Jac1859]Carl Gustav Jacob Jacobi, *Untersuchungen ¨uber die Differentialgleichung der hyper-* *geometrischen Reihe*, J. Reine Angew. Math. 56 (1859), 149–165.55,57 [Jag64]Hendrik Jager, *A multidimensional generalization of the Pad´e table. I–VI*, Indag. Math. 26 (1964), 193–249, Nederl. Akad. Wetensch. Proc. Ser. A 67.51,57 [Kat72]Nicholas M. Katz, *Algebraic solutions of differential equations (p-curvature and the* *Hodge filtration)*, Invent. Math. 18 (1972), 1–118.12 [Kol59]Ellis R. Kolchin, *Rational approximation to solutions of algebraic differential equa-* *tions*, Proc. Amer. Math. Soc. 10 (1959), 238–244.38,51 [KZ01]Maxim Kontsevich and Don Zagier, *Periods*, Mathematics unlimited—2001 and be- yond, Springer, Berlin, 2001, pp. 771–808.3,161

[Lan66]Serge Lang, *Introduction to transcendental numbers*, Addison-Wesley Publishing Co., Reading, Mass.-London-Don Mills, Ont., 1966.51 [Lan72]Naum S. Landkof, *Foundations of modern potential theory*, Die Grundlehren der math- ematischen Wissenschaften, vol. Band 180, Springer-Verlag, New York-Heidelberg, 1972, Translated from the Russian by A. P. Doohovskoy.125 [Led01]Michel Ledoux, *The concentration of measure phenomenon*, Mathematical Surveys and Monographs, vol. 89, American Mathematical Society, Providence, RI, 2001.59, 61 [Leg1794]Adrien-Marie Legendre, *El´ements de G´eom´etrie*, 1794.4 [Lin1882]Ferdinand von Lindemann, *Uber die Zahl ¨ π*, Math. Ann. 20 (1882), no. 2, 213–225. 3,4 [Lys18]Vladimir Genrikhovich Lysov, *On Diophantine approximants for the product of log-* *arithms*, 2018, https://keldysh.ru/papers/2018/prep2018_158.pdf (in Russian), pp. 1–20.191 [Mah53]Kurt Mahler, *On the approximation of π*, Indag. Math. 15 (1953), 30–42, Nederl. Akad. Wetensch. Proc. Ser. A 56.51 [Mah68], *Perfect systems*, Compositio Math. 19 (1968), 95–166.50 [Mah76], *Lectures on transcendental numbers*, Lecture Notes in Mathematics, vol. Vol. 546, Springer-Verlag, Berlin-New York, 1976.51 [Mah19a], *Ein Beweis der Transzendenz der P -adischen Exponentialfunktion*, Doc. Math. (2019), 325–331, Reprint of the original 1933 paper.21 [Mah19b], *On the approximation of logarithms of algebraic numbers*, Doc. Math. (2019), 527–555, Reprint of the original 1953 paper.51 [Mai1906] Edmond Maillet, ´ *Introduction `a la th´eorie des nombres transcendants et des propri´et´es* *arithm´etiques des fonctions*, 1906.51 [Mai27]Wilhelm Maier, *Potenzreihen irrationalen Grenzwertes*, J. Reine Angew. Math. 156 (1927), 93–148.25 [Mas16]David W. Masser, *Auxiliary polynomials in number theory*, Cambridge Tracts in Mathematics, vol. 207, Cambridge University Press, Cambridge, 2016.57,182 [Mat97]Lutz Mattner, *Strict definiteness of integrals via complete monotonicity of derivatives*, Trans. Amer. Math. Soc. 349 (1997), no. 8, 3321–3342.126 [Mil82]John Milnor, *Hyperbolic geometry: the first 150 years*, Bull. Amer. Math. Soc. (N.S.) 6 (1982), no. 1, 9–24.4 [Mil83], *On polylogarithms, Hurwitz zeta functions, and the Kubert identities*, En- seign. Math. (2) 29 (1983), no. 3-4, 281–322.4 [Mil92]Vitali Milman, *Dvoretzky’s theorem—thirty years later*, Geom. Funct. Anal. 2 (1992), no. 4, 455–479.59 [MS86]Vitali Milman and Gideon Schechtman, *Asymptotic theory of finite-dimensional* *normed spaces*, Lecture Notes in Mathematics, vol. 1200, Springer-Verlag, Berlin, 1986, With an appendix by M. Gromov.59 [Nag97]Makoto Nagata, *Regular singularities in G-function theory*, Analytic number theory (Kyoto, 1996), London Math. Soc. Lecture Note Ser., vol. 247, Cambridge Univ. Press, Cambridge, 1997, pp. 321–336.192 [Nai82]Mohan Nair, *A new method in elementary prime number theory*, J. London Math. Soc. (2) 25 (1982), no. 3, 385–391.199 [Nes88]Yuri V. Nesterenko, *Estimates for the number of zeros of certain functions*, New ad- vances in transcendence theory (Durham, 1986), Cambridge Univ. Press, Cambridge, 1988, pp. 263–269.53 [Nes96], *Modular functions and transcendence questions*, Mat. Sb. 187 (1996), no. 9, 65–96.53 [Nes08], *Algebraic independence of p-adic numbers*, Izv. Ross. Akad. Nauk Ser. Mat. 72 (2008), no. 3, 159–174.21 [Nes16], *On Catalan’s constant*, Trudy Mat. Inst. Steklova 292 (2016), no. Algebra, Geometriya i Teoriya Chisel, 159–176.154,163 [Nes19], *Mahler and transcendence: Effective constructions in transcendental number* *theory*, Doc. Math. (2019), 123–148.21 [Nev70]Rolf Nevanlinna, *Analytic Functions*, Die Grundlehren der mathematischen Wis- senschaften, Springer-Verlag, New York-Berlin, 1970.91,210

[Nie1909]Niels Nielsen, *Der eulersche dilogarithmus und seine verallgemeinerungen: Eine* *monographie*, Nova Acta Leop. 90 (1909), 121–212.155 [Nik80]Evgeny Mikhailovich Nikiˇsin, *Simultaneous Pad´e approximants*, Mat. Sb. (N.S.) 113(155) (1980), no. 4(12), 499–519, 637.51 [NP01]Yuri V. Nesterenko and Patrice Philippon (eds.), *Introduction to algebraic indepen-* *dence theory*, Lecture Notes in Mathematics, vol. 1752, Springer-Verlag, Berlin, 2001, With contributions from F. Amoroso, D. Bertrand, W. D. Brownawell, G. Diaz, M. Laurent, Yuri V. Nesterenko, K. Nishioka, Patrice Philippon, G. R´emond, D. Roy and

M. Waldschmidt.53
[NS91]Evgeny Mikhailovich Nikiˇsin and Vladimir Nikolaevich Sorokin, *Rational approxima-* *tions and orthogonality*, Translations of Mathematical Monographs, vol. 92, American Mathematical Society, Providence, RI, 1991, Translated from the Russian by Ralph

P. Boas.51,125
[Osg85]Charles F. Osgood, *Sometimes effective Thue–Siegel-Roth–Schmidt–Nevanlinna* *bounds, or better*, J. Number Theory 21 (1985), no. 3, 347–389.38,53 [Phi91]Patrice Philippon, *Sur des hauteurs alternatives. I*, Math. Ann. 289 (1991), no. 2, 255–283.4 [P´ol1923]George P´olya, *Sur les s´eries enti`eres a coefficients enti`ers*, Proc. London Math. Soc.

(2) 21 (1923), 22–38.7,68
[P´ol28], *Uber ¨ gewisse notwendige Determinantenkriterien f¨ur die Fortsetzbarkeit* *einer Potenzreihe*, Math. Ann. 99 (1928), no. 1, 687–706.8 [Pom69]Christian Pommerenke, *Hankel determinants and meromorphic functions*, Mathe- matika 16 (1969), 158–166.8 [PR21]Marc Pr´evost and Tanguy Rivoal, *Diagonal convergence of the remainder Pad´e ap-* *proximants for the Hurwitz zeta function*, J. Number Theory 222 (2021), 346–361. 192 [Pr´e96]Marc Pr´evost, *A new proof of the irrationality of ζ*(2) *and ζ*(3) *using Pad´e approxi-* *mants*, J. Comput. Appl. Math. 67 (1996), no. 2, 219–235.192 [PS98]A. N. Parshin and I. R. Shafarevich, *Number theory. IV*, Encyclopaedia of Mathemati- cal Sciences, vol. 44, Springer-Verlag, Berlin, 1998, Transcendental Numbers, *by Naum*

*I. Fel’dman and Yuri V. Nesterenko*, A translation of *Number theory. 4 (Russian)*, Ross. Akad. Nauk, Vseross. Inst. Nauchn. i Tekhn. Inform., Moscow, Translation by
N. Koblitz.57,190
[PZ84]Alberto Perelli and Umberto Zannier, *On recurrent mod p sequences*, J. Reine Angew. Math. 348 (1984), 135–146.13,17,37,44,206,209 [Rie38]Marcel Riesz, *Int´egrales de Riemann–Liouville et potentiels*, Acta sci. math. Szeged 9 (1938), 1–42.125,126 [Riv00]Tanguy Rivoal, *La fonction zˆeta de Riemann prend une infinit´e de valeurs irra-* *tionnelles aux entiers impairs*, C. R. Acad. Sci. Paris S´er. I Math. 331 (2000), no. 4, 267–270.5,51 [Riv06], *Nombres d’Euler, approximants de Pad´e et constante de Catalan*, Ramanujan

J. 11 (2006), no. 2, 199–214.163
[Riv19], *Les E-fonctions et G-fonctions de Siegel*, 2019, p. 77.190 [Rob68]Raphael M. Robinson, *An extension of P´olya’s theorem on power series with integer* *coefficients*, Trans. Amer. Math. Soc. 130 (1968), 532–543.68,196 [Rot55]Klaus F. Roth, *Rational approximations to algebraic numbers*, Mathematika 2 (1955), 1–20; corrigendum, 168.39 [Roy90]Ranjan Roy, *The discovery of the series formula for π by Leibniz, Gregory and Ni-* *lakantha*, Math. Mag. 63 (1990), no. 5, 291–306.3 [RR91]Svetlozar Rachev and Ludgar R¨uschendorf, *Approximate independence of distribu-* *tions on spheres and their stability properties*, Ann. Probab. 19 (1991), no. 3, 1311–

1337.59
[RT86]Georges Rhin and Philippe Toffin, *Approximants de Pad´e simultan´es de logarithmes*,

J. Number Theory 24 (1986), no. 3, 284–297.192
[RV96]Georges Rhin and Carlo Viola, *On a permutation group related to ζ*(2), Acta Arith. 77 (1996), no. 1, 23–56.85 [RV05], *The permutation group method for the dilogarithm*, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005), no. 3, 389–437.25

[RV19], *Linear independence of 1,* Li1*and* Li2, Mosc. J. Comb. Number Theory 8 (2019), no. 1, 81–96.25 [Sal07]Vladislav Kh. Salikhov, *On the irrationality measure of* ln 3, Dokl. Akad. Nauk 417 (2007), no. 6, 753–755.29 [SB85]Jan Stienstra and Frits Beukers, *On the Picard–Fuchs equation and the formal Brauer* *group of certain elliptic K*3*-surfaces*, Math. Ann. 271 (1985), no. 2, 269–304.159 [Sch36]Theodor Schneider, *Uber ¨ die Approximation algebraischer Zahlen*, J. Reine Angew. Math. 175 (1936), 182–192.39 [Sch66]Laurent Schwartz, *Th´eorie des distributions*, Publications de l’Institut de Math´ematique de l’Universit´e de Strasbourg, vol. IX-X, Hermann, Paris, 1966, Nou- velle ´edition, enti´erement corrig´ee, refondue et augment´ee.125 [Shi59]Andrei Borisovich Shidlovskii, *A criterion for algebraic independence of the values of* *a class of entire functions*, Izv. Akad. Nauk SSSR Ser. Mat. 23 (1959), 35–66.38, 46,51 [Shi89], *Transcendental numbers*, De Gruyter Studies in Mathematics, vol. 12, Walter de Gruyter & Co., Berlin, 1989, Translated from the Russian by Neal Koblitz, With a foreword by W. Dale Brownawell.38,51 [Sie1921]Carl Ludwig Siegel, *Approximation algebraischer Zahlen*, Math. Z. 10 (1921), no. 3-4, 173–213.39 [Sie37], *Die Gleichung axn–byn*= *c*, Math. Ann. 114 (1937), no. 1, 57–68.56,57 [Sie49], *Transcendental Numbers*, Annals of Mathematics Studies, vol. No. 16, Prince- ton University Press, Princeton, NJ, 1949.52 [Sor96]Vladimir Nikolaevich Sorokin, *On the measure of transcendency of the number π*2, Mat. Sb. 187 (1996), no. 12, 87–120.51 [Sor16], *On Salikhov’s integral*, Trans. Moscow Math. Soc. (2016), 107–126.29,85 [Sta23] *In Pascal’s triangle without the* 1*s, what is the sum of squares of reciprocals?*, Mathe- matics Stack Exchange, 2023, https://math.stackexchange.com/q/4828596 (version: 2023-12-17).3 [Sto74]Kenneth Stolarsky, *Algebraic numbers and Diophantine approximation*, Pure and Ap- plied Mathematics, vol. No. 26, Marcel Dekker, Inc., New York, 1974.60 [SZ90]Gideon Schechtman and Joel Zinn, *On the volume of the intersection of two Lnpballs*, Proc. Amer. Math. Soc. 110 (1990), no. 1, 217–224.59 [Thu77]Axel Thue, *Selected mathematical papers of Axel Thue*, Universitetsforlaget, Oslo– Bergen–Tromsø, 1977, with an introduction by Carl Ludwig Siegel.35,56,57 [Thu82]William P. Thurston, *Three-dimensional manifolds, Kleinian groups and hyperbolic* *geometry*, Bull. Amer. Math. Soc. (N.S.) 6 (1982), no. 3, 357–381.4 [Thu97], *Three-dimensional geometry and topology. Vol. 1*, Princeton Mathematical Series, vol. 35, Princeton University Press, Princeton, NJ, 1997, Edited by Silvio Levy. 4 [vdP80]Alfred van der Poorten, *Some wonderful formulae ... footnotes to Ap´ery’s proof of the* *irrationality of ζ*(3), S´eminaire Delange-Pisot-Poitou, 20e ann´ee: 1978/1979. Th´eorie des nombres, Fasc. 2 (French), Secr´etariat Math., Paris, 1980, pp. Exp. No. 29, 7. 174 [vdP79], *A proof that Euler missed...Ap´ery’s proof of the irrationality of ζ*(3), Math. Intelligencer 1 (1978/79), no. 4, 195–203, An informal report.3,5,18,174 [Vio04]Carlo Viola, *The arithmetic of Euler’s integrals*, Riv. Mat. Univ. Parma (7) 3* (2004), 119–149.85 [Wan04]Julie Tzu-Yueh Wang, *An effective Schmidt’s subspace theorem over function fields*, Math. Z. 246 (2004), no. 4, 811–844.38,54 [Wei1885]Karl Weierstrass, *Zu Lindemann’s Abhandlung: ‘Uber ¨ die Ludolph’sche Zahl”.*, Sitzungsberichte der K¨oniglich Preussischen Akademie der Wissen-schaften zu Berlin 5 (1885), no. 2, 1067–1085.3,4 [Wei77]Andr´e Weil, *Remarks on Hecke’s lemma and its use*, Algebraic number theory (Kyoto Internat. Sympos., Res. Inst. Math. Sci., Univ. Kyoto, Kyoto, 1976), Japan Soc. Promotion Sci., Tokyo, 1977, pp. 267–274.161 [Wir71]Eduard Wirsing, *On approximations of algebraic numbers by algebraic numbers of* *bounded degree*, 1969 Number Theory Institute (Proc. Sympos. Pure Math., Vol. XX,

State Univ. New York, Stony Brook, N.Y., 1969), Proc. Sympos. Pure Math., vol. Vol. XX, Amer. Math. Soc., Providence, RI, 1971, pp. 213–247.39,60,61 [Zag09]Don Zagier, *Integral solutions of Ap´ery-like recurrence equations*, Groups and sym- metries, CRM Proc. Lecture Notes, vol. 47, Amer. Math. Soc., Providence, RI, 2009, pp. 349–366.1,6,10,18,159,161,162,163,164,199 [Zan09]Umberto Zannier, *Lecture notes on Diophantine analysis*, Appunti. Scuola Normale Superiore di Pisa (Nuova Serie) [Lecture Notes. Scuola Normale Superiore di Pisa (New Series)], vol. 8, Edizioni della Normale, Pisa, 2009, With an appendix by Francesco Amoroso.57 [Zan14]Umberto Zannier (ed.), *On some applications of Diophantine approximations*, Quaderni/Monographs, vol. 2, Edizioni della Normale, Pisa, 2014, A translation of Carl Ludwig Siegel’s “Uber einige ¨ Anwendungen diophantischer Approximationen” by Clemens Fuchs, With a commentary and the article “Integral points on curves: Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier.8,25,52,55, 182,189 [Zha95]Shouwu Zhang, *Positive line bundles on arithmetic varieties*, J. Amer. Math. Soc. 8 (1995), no. 1, 187–221.98,131 [Zud01]Wadim Zudilin, *One of the numbers ζ*(5)*, ζ*(7)*, ζ*(9)*, ζ*(11) *is irrational*, Uspekhi Mat. Nauk 56 (2001), no. 4(340), 149–150.5 [Zud03], *An Ap´ery-like difference equation for Catalan’s constant*, Electron. J. Com- bin. 10 (2003), Research Paper 14, 10.163 [Zud14], *Two hypergeometric tales and a new irrationality measure of ζ*(2), Ann. Math. Qu´e. 38 (2014), no. 1, 101–117.85,192 [Zud17], *A determinantal approach to irrationality*, Constr. Approx. 45 (2017), no. 2, 301–310.8,23,28,163 *Email address*: fcale@math.uchicago.edu

The University of Chicago, 5734 S University Ave, Chicago, IL 60637, USA

*Email address*: dimitrov@caltech.edu

Department of Mathematics, California Institute of Technology, Pasadena, CA 91125, USA

*Email address*: yungqing.tang@berkeley.edu

Department of Mathematics, University of California, Berkeley, Evans Hall, Berke- ley, CA 94720, USA
