# arXiv:2408.15403v2 [math.NT] 16 Sep 2024

## THE LINEAR INDEPENDENCE OF 1, ζ(2), AND L(2,χ−3)

FRANK CALEGARI, VESSELIN DIMITROV, AND YUNQING TANG

Abstract. We prove the irrationality of the classical Dirichlet L-value L(2, χ−3) =

1 22

1 42 −

1 52

1 72 −

1 82

1 12 −

+

+

+ . . . .

The argument applies a new kind of arithmetic holonomy bound to a wellknown construction of Zagier [Zag09]. In fact our work also establishes the Q-linear independence of 1, ζ(2) and L(2, χ−3). We also give a number of other applications of our method to other problems in irrationality.

Contents

- 1. Introduction 3

- 1.1. Dirichlet L-values 3
- 1.2. Comparisons to the work of Ape´ry 5
- 1.3. The paths to Theorems A and C, and an outline of the paper 9

- 2. The main arithmetic holonomy bound 11

- 2.1. The algebraic case 11
- 2.2. Denominators 12
- 2.3. A preview of the various holonomy bounds 14
- 2.4. Variants of the Nevanlinna growth characteristic 15
- 2.5. Arithmetic holonomy bounds, basic form 16
- 2.6. Siegel’s G-functions 17
- 2.7. Univalent holonomy bounds and an arithmetic characterization of the logarithm 19
- 2.8. Arithmetic characterizations beyond the logarithm 23
- 2.9. Overconvergence and univalent leaves 25
- 2.10. First irrationality proofs 27
- 2.11. The multivalent case: first new linear independence results 29
- 2.12. How we prove holonomy bounds 34
- 2.13. Refined methods 36


- 3. Filtered evaluation modules and Functional Transcendence 46

- 3.1. The evaluation module for Cartesian products 46
- 3.2. Functional bad approximability 50
- 3.3. Some explicit constructions of Hermite–Pade´ approximants 54
- 4. Concentration of measure 59


- 4.1. The Erdo¨s–Tura´n bound 60


- 4.2. The large deviations bound 60
- 5. The cost of an integration 62
- 6. The fine holonomy bound 66

- 6.1. Horizontal integration 70
- 6.2. The auxiliary construction 72
- 6.3. The box principle step: proof of Lemma 6.2.6 75
- 6.4. Seeding 76
- 6.5. Equidistribution 77
- 6.6. Denominator arithmetic 81
- 6.7. Proof of Theorem 6.0.2 87
- 6.8. Completion of the proof of Theorem 2.8.4 87


- 7. Convexity in Bost’s slopes method 89 1




- 7.1. Improvements from convexity 91
- 7.2. A brief review of Bost’s slopes method 94
- 7.3. The Bost–Charles bound 97
- 7.4. The convexity enhancement of the Bost–Charles bound 105
- 7.5. Binomial metrics: proof of Theorem 7.1.13 109
- 7.6. A further improvement 113
- 7.7. On bypassing the Kolchin–Shidlovsky type theorems from § 3.2 117
- 8. The finer holonomy bound with the Bost–Charles integral 122

- 8.1. Comparison of the Bost–Charles and the Rearrangement integrals 124
- 8.2. Proof of Theorem 8.0.1 129
- 8.3. The slopes method in Theorem 6.0.2 144


- 9. The relationship between Y (2) and Y0(2) 146
- 10. Pure functions on P1 ∖ {0, 1, ∞} and on P1 ∖ {0, 4, ∞} 153

- 10.1. Five functions of type [1, . . . , n]2 on P1 ∖ {0, 1, ∞} 153
- 10.2. Added integrations 156
- 10.3. The multiple polylogarithm ring 156


- 11. Zagier’s sequences A and C 159

- 11.1. Definitions and basic properties 159
- 11.2. The symmetrization of H(x) 164


- 12. Functional Linear Independence 164


- 12.1. Linear Independence of pure functions and Zagier functions 167
- 13. Proof of the linear independence of 1, ζ(2), and L(2, χ−3) 171
- 14. Products of two logarithms 174

- 14.1. Hadamard products and Ape´ry limits 176
- 14.2. The differential equation L(GA) = 0 179
- 14.3. Linear Independence of pure functions and functions arising from G 184
- 14.4. Location of the singularities 186
- 14.5. The proof of Theorem C 187


- 15. Complements and further questions 189


- 15.1. Comparison to the Siegel–Bombieri–Chudnovsky theory 189
- 15.2. Integral holonomic modules 193
- 15.3. Quantitative aspects of linear independence 196
- 15.4. The structure ring 196
- 15.5. Algorithmic Questions 197
- 15.6. The Gelfond–Schnirelman topic 198
- 15.7. A historical note and acknowledgments 199


- Appendix A. Choosing a contour 199

- A.1. Preliminaries on Lunes 200
- A.2. Gobbles 201
- A.3. Slits 202
- A.4. Combining multiple slits and lunes 203
- A.5. A contour for the L(2, χ−3) problem 205
- A.6. A contour for the logarithm problem 205


- Appendix B. A dynamic box principle 206


- B.1. Evaluation module 207
- B.2. Box principle 208
- B.3. Diophantine analysis of the lowest order coefficient 209 References 210


1. Introduction

- 1.1. Dirichlet L-values. The values of the Riemann zeta function ζ(k) for positive integers k, and more generally the Dirichlet L-values


∞

χ(n) nk

L(k,χ) =

n=1

for quadratic characters χ, have long been a source of interest to mathematicians. Suppose that χ is a primitive quadratic character of conductor D, where we use the convention that the sign of D is the sign of χ(−1). Starting with work of Euler [Eul1735] and Dirichlet [Dir1837] (or even far before that in the special case of D = −4 and k = 1 [Roy90]), we know that, for positive integers k:

 

√

D · Q×, k even and χ(−1) = 1, πk ·

πk ·

√

−D · Q×, k odd and χ(−1) = −1, √

L(k,χ) ∈

(1.1.1)



D log |Q×| ∖ {1} , k = 1, χ(−1) = 1, and D ̸= 1.

Combined with Lindemann’s theorem [Lin1882] that π is transcendental and Weierstrass’s extension [Wei1885] to the transcendence of the natural logarithms of algebraic numbers other than 0 or 1, one knows all of these values to be transcendental. The remaining L-values are far less well understood. Indeed, in the (approximately) last 140 years since [Wei1885] only a single further explicit number L(k,χ) has been shown to be irrational, namely Ap´ery’s unexpected 1978 proof that ζ(3) is irrational [Ape79, vdP79, Coh78]. In this paper, we establish the irrationality of a new L-value L(k,χ); in some sense the “simplest” open case corresponding to k = 2 and the character χ = χ−3 of smallest possible conductor:

## Theorem A. The period

∞

1 (3n + 1)2 −

1 (3n + 2)2

L(2,χ−3) =

= 0.7813024128964862968...

n=0

1

log(x)dx 1 + x + x2

dxdy y(1 + x + x2)

= −

=

1≥y≥x≥0

0

is irrational. More generally, the three periods 1,π2,L(2,χ−3) are linearly independent over Q.

The formula above exhibits L(2,χ−3) as a period in the sense of Kontsevich– Zagier [KZ01]. There are a panoply of other more complicated expressions for L(2,χ−3) as an integral, or an infinite sum, for example, the following sum of hypergeometric type ([HPHP11, §3]):

∞

(4 − 15n)(−27)n n3

1 27

L(2,χ−3) =

,

2 3n n

2n n

n=1

or, more serendipitously, in terms of the sum of the inverse squares of the entries greater than one in Pascal’s triangle [Sta23]:

1 n m

1 3

L(2,χ−3) = −

+

2.

n&gt;m&gt;0

The constant 3√3L(2,χ−3)/4 = Im(Li2(eπi/3)) = 32 ·Im(Li2(e2πi/3)) = 1.014941... is the volume of the regular ideal hyperbolic tetrahedron (the one of the maximal

volume), and is also the volume of the non-compact hyperbolic manifold with minimal volume [Ada87] (the Gieseking manifold, whose orientable double cover is the complement of the figure 8 knot [Thu97]). It is an open problem to show that the volumes of hyperbolic 3-manifolds are not all rationally related (see [Thu82, Problem 23], and [Mil82, Mil83]). While our result does not have any direct implications for this question, it is the first unconditional result to make contact with the arithmetic nature of these volumes. Another appearance of L(2,χ−3) is in Smyth’s formula [BZ20, Prop. 3.4]

3√3 4π

1

1

log |1 + e2πis + e2πit|dsdt (1.1.2)

L(2,χ−3) = m(1 + x + y) :=

0

0

linking L(2,χ−3) to the Mahler measure of the simplest essentially bivariate polynomial 1 + x + y, or equivalently in the language of Diophantine and Arakelov geometry [Phi91, BGS94], to the canonical height of the subvariety 1 + x + y = 0 of the linear algebraic torus G2m. Unfortunately, while the nonvanishing Mahler measures of the integer univariate polynomials are all known to be transcendental by the Hermite–Lindemann–Weierstrass theorem [Her1874, Lin1882, Wei1885], our result has no direct bearing on the conjectured irrationality of any such canonical heights! (We do, incidentally, also prove the irrationality of the Mahler measure of the rational coefficients bivariate polynomial (1+x+y)4/3, which is not a canonical height. This is in Theorem 2.11.17.)

An immediate consequence of Theorem A is the irrationality of the following values of the “trigamma” function ψ1(z) =

∞

1 (z + n)2

= ζ(2,z):

n=0

Corollary B. The following numbers are irrational:

2π2 27

1 12

1 42

1 72

1 102

L(2,χ−3) 2

+

+

+

+ ... =

+

,

2π2 27

1 52

1 82

1 112

L(2,χ−3) 2

1 22

+ ... = −

+

+

+

+

,

π2 18

1 12

1 72

1 132

1 192

5L(2,χ−3) 8

+

+

+

+ ... =

+

,

π2 18

1 112

1 172

1 232

5L(2,χ−3) 8

1 52

+ ... = −

+

+

+

+

.

Note that since ψ1(x + 1) − ψ1(x) + 1/x2 = 0, it also follows from Theorem A (together with the fact that ψ1(1) = π2/6 and ψ1(1/2) = π2/2) that ψ1(n/6) is irrational for any n ∈ N&gt;0. These are the first new irrationality results for ψ1 since Legendre’s proof in 1794 [Leg1794] that π2 is irrational!

As another application of what turns out to be exactly the same argument, we also prove the following irrationality result for certain products of two logarithms (see Theorem 14.0.1 in § 14).

Theorem C. Let m,n ∈ Z ∖ {−1,0} be integers such that

1 m

1 n

log 1 +

log 1 +

1 106

- m

- n − 1 &lt;


. Then

is irrational. Moreover, for m ̸= n, the following are linearly independent over Q: 1, log 1 +

1 m

1 n

1 m

1 n

, log 1 +

, log 1 +

log 1 +

.

- 1.2. Comparisons to the work of Ap´ery. Ap´ery’s proof [vdP79] consisted of finding an explicit sequence of rational approximations which converged “sufficiently quickly” to ζ(3) to prove that ζ(3) is irrational. Ever since Ap´ery’s result, considerable effort has been expended in searching for analogous sequences which demonstrate the irrationality of other L-values L(k,χ) beyond those of the form (1.1.1). Unfortunately, despite enormous efforts, no such sequences have ever been found.1 In particular, in this paper, we do not find (directly) any new convergent sequences


to L(2,χ−3). Instead, we show how one can exploit the arithmetic nature of known approximations (found by Ap´ery and others) in a more subtle way using both methods from transcendental number theory and complex analysis.

In order to introduce our main idea, we begin with an exposition and then a reformulation of some of the key features of Ape´ry’s proof. The first remark to make is that Ap´ery’s proof uses very little number theory; indeed the only number theoretic input is a (weak form) of the prime number theorem and the following elementary lemma:

Lemma 1.2.1. If there is a δ &gt; 0 and a sequence of rational numbers pn/qn ̸= β with qn → ∞ such that

1 qn1+δ

pn qn

β −

&lt;

n = 1,2,..., then β is irrational.

This lemma is true even with the weaker hypothesis that |β − pn/qn| = o(1/qn). Ap´ery writes down a pair of power series A(x),B(x) ∈ Q x and the linear combination

∞

xn (bn − ζ(3)an).

P(x) = B(x) − ζ(3)A(x) =

n=0

The coefficients an and bn are rational numbers, and more precisely: an ∈ Z, [1,2,3,...,n]3bn ∈ Z.

Here and throughout our paper, we follow the conventional notation [1,2,...,n] for the lowest common multiple of the first n integers. The prime number theorem determines the growth rate of these denominators:

log[1,2,3,...,n] = n + o(n).

At the same time, Ap´ery proves that A(x) (and B(x)) have radius of convergence (√2 − 1)4 whereas P(x) has radius of convergence exactly (√2 + 1)4. Now one exploits the inequality

√

4log(

2 + 1) &gt; 3 (1.2.2)

1One significant step which is not directly related to the irrationality of specific L-values is the theorem of Ball and Rivoal [Riv00, BR01] that infinitely many odd zeta values are irrational. One refinement by Zudilin [Zud01] proves that at least one of the values ζ(5), ζ(7), ζ(9) and ζ(11) is irrational.

to deduce, by Lemma 1.2.1 with pn/qn = bn/an and

4log(√2 + 1) − 3 4log(√2 + 1) + 3

δ =

,

that ζ(3) ∈/ Q.

There are a number of other situations where one can construct functions A(x), B(x) of a similar flavour so that a particular linear combination P(x) = B(x) − ηA(x) has extra convergence properties, and where η = L(k,χ) turns out to be the unique complex number characterized in this way. But the analogous inequality (1.2.2) always seems to fail,2 and one can draw no consequences about the arithmetic of the corresponding L-value. (For one particularly interesting study of sequences of the form considered by Ap´ery, see [Zag09]. In our proof of Theorem A, we will make a central use of some of the sequences (re-)discovered by Zagier in his search.)

The starting point of our investigation is that, even when the analogue of (1.2.2) fails as it usually does, the functions P(x) arising in these constructions have more structure which has not previously been exploited. Ap´ery’s functions A(x) and B(x) turn out to satisfy a linear ordinary differential equation (ODE) with coefficients in Z[x] which only has (regular) singular points at x = 0, ∞, and (√2 ± 1)4. The function P(x) arises as the unique (up to scalar) linear combination of the two dimensional space of solutions to this ODE which are holomorphic at 0 with the additional property that it is also holomorphic at (√2−1)4. This implies that P(x), for example, is not merely holomorphic on the disc of radius (√2+1)4, but extends to a holomorphic function on all of C ∖ [(√2 + 1)4,∞), or (more relevantly for our ultimate purposes, but less important for the introduction) to a function on the universal cover of

√

√

P1 ∖ {0,(

2 − 1)4,(

2 + 1)4,∞}

which is holomorphic at x = 0 and overconverges beyond the first singularity (√2− 1)4. All Ap´ery uses is that P(x) is holomorphic on the disc of radius (√2 + 1)4.

Now imagine an analogous situation where A(x) and B(x) are holomorphic (at x = 0) solutions to an ODE3 with regular singular points at 0, ∞ and a pair of real numbers 0 &lt; α &lt; β, and P(x) = A(x) − ηB(x) is a linear combination which is also holomorphic at α, but whose analytic continuation has a singularity at β and does not analytically continue to a meromorphic function at x = β. But now suppose — taking into account the denominators of an and bn — that the constant β is not large enough to imply that the corresponding convergents pn/qn satisfy Lemma 1.2.1. Is there a way to exploit the fact that not only is P(x) a holomorphic function on the disc of radius β, but also extends to a holomorphic function on C ∖ [β,∞) and on the universal cover of P1 ∖ {0,α,β,∞}?

To make things simpler (too simple, in fact — we will return to the issue of the necessity of denominators), let us momentarily suppose that the an and bn are actually integers. To run Ape´ry’s proof scheme via Lemma 1.2.1, it then would have sufficed that β &gt; 1. Lemma 1.2.1 in this case has the following alternate formulation:

2except in one notable example found by Ape´ry himself with η = ζ(2). 3By this we mean: a linear ODE over Q(x), as always in this paper.

Lemma 1.2.3 (Simple Lemma). An integer power series in Z x that defines a holomorphic function on the disc |x| &lt; R of a radius R &gt; 1 is a polynomial.

In our running example, if β &lt; 1, we can deduce nothing from Lemma 1.2.3, but we can still derive that P(x) is holomorphic on C ∖ [β,∞). There is an entire subject devoted to more subtle extensions of Lemma 1.2.3, beginning with the Theorem of Borel–P´olya [Ami75, Chapter 5], which allows one to make conclusions about P(x) ∈ Z x from weaker analytic hypotheses than simply converging on a disc of sufficiently large radius. We recall (a special case of) this theorem now. If Ω ⊂ C is a simply connected open region containing 0, then, from the Riemann mapping theorem, there exists a biholomorphic map φ : D → Ω with φ(0) = 0. The map φ is unique up to biholomorphisms of the unit disc fixing 0, which are all given by rotations. In particular, the invariant |φ′(0)| does not depend on the choice of φ, and (by definition) is equal to the conformal radius ρ(Ω,0) of Ω at 0. The conformal radius of the disc DR = D(0,R) is equal to R (via the map φ(z) = Rz), but the conformal radius of any other Ω is strictly larger than the radius of the largest disc contained in Ω and centered at z = 0. We have:

- Theorem 1.2.4 (Borel–P´olya, [P´ol1923]). A power series P(x) ∈ Z x that continues analytically to a simply connected open region 0 ∈ Ω ⊂ C of conformal radius ρ(Ω,0) = |φ′(0)| &gt; 1 is necessarily a rational function: P(x) ∈ Q(x).


For example, the biholomorphic map φ : D → C ∖ [β,∞), z  →

4βz (1 + z)2

shows that C ∖ [β,∞) has conformal radius |φ′(0)| = 4β. It follows from Theo-

- rem 1.2.4 in our imagined example above that P(x) is a rational function as soon


- as 4β &gt; 1, contradicting the assumption that P(x) was not meromorphic at β, and implying that η is irrational. This is already clearly an improvement on the condition that β &gt; 1. (The basic idea for this special case of P´olya’s theorem is sketched in Remark 1.2.5 at the end of this introduction.)


Even beyond Theorem 1.2.4 (as we shall discuss in Section 2 below), there are algebraicity theorems of Andre´ and others with even weaker hypotheses that allow one to deduce that P(x) is algebraic over Q(x) (see [And04, And89] and [CDT21]), which can often be ruled out directly in practice for any particular P(x).

The main thrust of our paper is in adapting and honing up the methods of Borel, P´olya, and Andr´e to fit into the Ape´ry irrationality proofs context. The algebraicity criteria as such do not apply, because the power series A(x) and B(x) of relevance to Ap´ery style proofs never (both) have integral coefficients. And indeed, when one introduces denominators (even of some controlled flavour), it turns out that algebraicity is no longer the right property to consider. To begin with, a theorem of Eisenstein [BG06, §11.4] states that the power series expansion of any algebraic function in Q(x) ∩ Q x has Z[1/S] coefficients for some S ∈ N&gt;0. But from the point of view of the various proofs of Borel’s theorem (and its variations), if P(x) ∈ Z x , then so too are all of its powers; but if P(x) has denominators, then the powers of P(x) typically have worse denominators. An example to keep in mind is

∞

xn n

−log(1 − x) =

.

n=1

This function has the property that multiplication by [1,2,3,...,n] (of order en) simultaneously clears the denominators of the first n coefficients. But in order to clear the denominators of the first n coefficients of logm(1−x), one has to multiply by a denominator of order

- 1

- 2


1 m

[1,2,...,n]×[1,...,n/2]×···×[1,...,n/m] = exp n 1 +

+ ... +

+ o(n) .

Here and throughout the paper by [1,2,3,...,bn] for b ∈ R&gt;0 we mean by abuse of notation [1,2,3,...,⌊bn⌋]. On the other hand, differentiation does preserve the property of controlled denominator growth. Hence, instead of an algebraicity theorem, one should expect an arithmetic holonomy bound, where one bounds the dimension of a Q(x)-vector space generated by functions with certain denominator growth and analytic properties, and which is closed under differentiation. This in particular implies that, in the appropriate generalization of the Borel–P´olya conditions, the solutions — a precise formulation is given by Corollary 2.6.1, to be discussed in detail in the next section — are G-functions in the sense of Siegel (see [Zan14] and [DGS94, §VIII.1], see also Definition 15.1.1). Moreover, one can hope to give a — good enough — explicit bound on the order of the G-function (that is, the rank of the Q(x)-module generated by G and its derivatives), which — in a given situation — contradicts the structure of some explicit approximation function P(x) = B(x) − ηA(x). When this is achieved, the ultimate contradiction is in the supposition that P(x) ∈ Q x , that is that η ∈ Q.

These arithmetic holonomy bounds are ultimately the main concern of this paper, and we take up a detailed introduction to them in our next section § 2.

- Remark 1.2.5. In a very special case, a hint in this direction has been previously proposed (although without any application to a new irrationality proof) by Zudilin [Zud17], who isolated a condition on the linear forms cn = bn − ηan which

implies an analytic continuation of the generating function P(x) = ∞n=0 cnxn to a slit plane C∖[β,∞). Whereas Ap´ery’s use of the convergence radius focused on the

decay rate β−n+o(n) of the coefficients cn, Zudilin highlights the improved decay rate (4β)−n

2+o(n2) of the sequence of Hankel determinants det(ci+j)ni,j=0; this is indeed a well-known consequence [P´ol28, Pom69] of the analyticity of P(x) on C∖[β,∞). The latter is in fact closely linked to the proof of Theorem 1.2.4 in this particular case of Ω = C ∖ [β,∞) with β &gt; 1/4: if all cn ∈ Z, the Hankel determinants are also rational integers, therefore they vanish from some point onward if they decay at an exponential rate smaller than one, and finally this means P(x) ∈ Q(x) by the rationality criterion of Kronecker. Quantifying the denominator of the Hankel determinant in the case cn ∈ Q leads as well to Zudilin’s determinantal criterion for η ∈/ Q. See § 2.7.7 for a precise formulation and a generalization. △

- Remark 1.2.6 (A remark on exposition). We take the point of view that the readership of this paper might include mathematicians not familiar with either the details of our previous paper [CDT21] or the methods of Diophantine analysis more broadly. At the risk of interrupting the flow of the exposition, we have included a number of expositional asides denoted by “basic remarks” throughout the paper which are intended to help orient the reader less familiar with this material; the expert should feel free to skip over these.
- Remark 1.2.7 (A remark on notation). We shall use N = {0,1,2,...} to denote the natural numbers with zero, and N&gt;0 to denote the positive integers. Depending


on the context, P1 will signify either a scheme isomorphic to ProjZ[T0,T1] (the projective line over Z), or the complex manifold P1(C) of its C-valued points

(the Riemann sphere with coordinate z := T0/T1, elsewhere commonly denoted C or CP1). A similar ambiguity is adopted for the modular stacks Y0(2) and Y (2). The complex disc D(0,R) of radius R ∈ (0,∞] in the relevant coordinate (always clear by the context, but most frequently denoted z) will be denoted by DR, and we shall write D := D1 for the unit radius disc and D for its closure in C. The unit circle ∂D = {e2πiθ : θ ∈ [0,1]} is denoted T and its uniform measure dθ is denoted µHaar. For a connected complex manifold M, we shall denote by O(M) and M(M), respectively, the ring of holomorphic functions the field of meromorphic functions on M. The notation O(D) and M(D) is used for the corresponding functions on some unspecified open neighborhood of the closed unit disc D ⊂ C. Throughout our paper, we will usually write q := eπiτ for τ belonging to the upper half plane H, although we will occasionally write q = e2πiτ. (As noted in [CDT21], this is forced upon us by historical convention, but we always use the first choice unless explicitly stated otherwise.) By a mild and harmless notational abuse, the modular lambda function

4

2/4

qn

∞

8

1 + q2n 1 + q2n−1

λ(q) := n∈1+2Z

: H → C∖{0,1}, {q = 0}  → 0

4 = 16q

n=1

2/4

qn

n∈2Z

(1.2.8) will be written in the cusp-filling coordinate q ∈ D := {|q| &lt; 1} rather than τ = log(q)/(πi). The letter e is generally reserved for the Euler constant e ≈ 2.718281. Finally, we admit a minor notational abuse by adopting the convention of writing X ∖ {A,B} := X ∖ (A ∪ B) for any subsets A and B of a set X.

- 1.3. The paths to Theorems A and C, and an outline of the paper. The following leitfaden (Figure 1.3.0) gives in summary the logical structure of our paper. Here the pair of dotted lines indicates that there are two alternate paths to Theorems A and C, either through § 6 (by multivariable methods, based on measure concentration) or § 7 (by single variable methods, based on some Arakelov theory and Bost’s inequality on evaluation heights). We also omit § B, which is most closely related (though there is no dependency in either direction) to § 7. There could be some (modest) economy if we restricted ourselves to the shortest possible proof of Theorem A. However, with a view to both future developments and applications, we felt it was better to include all these new ideas. In many ways this reflects our experience with our previous paper [CDT21] which included three proofs of the main holonomicity theorem [CDT21, Theorem 2.0.1]. One of the referees of that paper recommended removing one particular proof of this theorem whose ideas subsequently proved essential for the advances in this paper.


We now very briefly outline the paper. Section § 2 is mainly introductory, although §§ 2.5–2.11 present a basic form of our main results (which will not be proved until § 6) together with some applications, and §§ 2.12–2.13 outlines our approach to proving holonomy bounds, which is followed up in precise detail in § 3,

§§ 2.9, 2.12, 2.13 § 3 § 4 § 5

§ 6 § 7 § 8

§ 10 § 9

Theorem 7.0.1 Theorem 6.0.2 Theorem 7.1.6 § 12

§ 11

Theorem 2.5.1

§§ 2.7, 2.8, 2.10, 2.11

§ A.5 § 13, Theorem A, § 14, Theorem C § A.6

§ A

Figure 1.3.0. Leitfaden: paths to Theorems A and C

with elements of functional transcendence theory. In § 3, we also include some further exposition of related material in its proper historical context, intended to help place our ideas into a broader context. In § 4, we collect some basic facts concerning large deviations and the concentration of measure phenomenon in high dimensions. In § 5, we introduce the idea (possibly counterintuitive in light of the discussions in § 2) that it can sometimes be useful to integrate our putative functions despite introducing new denominators. Also included are some technical computations related to extra denominators arising from integrations, which follow from the prime number theorem. In § 6, we prove our first main holonomy bound

- Theorem 6.0.2. In § 7, based on the work of Bost and Charles [BC22], we prove our second main holonomy bound (or more precisely, several closely related bounds) using Bost’s slopes method framework. In particular, Theorem 7.0.1 is essentially the bound of Bost–Charles in [BC22] incorporated with our treatment of denominators in § 6; Theorem 7.1.6 is a further improvement of Theorem 7.0.1 using the convexity property of a growth characteristic function which is closely related to the Bost–Charles bound and behaves similarly to a Nevanlinna characteristic function. In § 8, we unify our methods from §§ 6–7 and obtain, with an eye to future applications, the sharpest holonomy bound in our paper. In sections §§ 9–12 we return to a discussion of specific templates (situations in which the denominator types and singularities are fixed) in order to prepare for the application of our holonomy bounds to our main irrationality results. In § 9, we use the map of modular


curves Y (2) → Y0(2) to relate two templates over P1∖{0,1,∞} and P1∖{0,4,∞}, respectively. In § 10, we discuss some G-functions on P1 ∖ {0,1,∞} with simple denominator types (most of them well-known, but also one which was surprising to us), and in § 11 we introduce certain local systems arising in [Zag09] which, contingent on a hypothetical linear dependence of 1, π2, and L(2,χ−3), give rise to more G-functions. § 12 is concerned with proving the linear independence of all these functions over C(x). In §§ 13 and 14 we give the proofs of Theorems A and C respectively, using some explicit computations which are explained in detail in § A. (For a proof of Theorem C only, a number of subsections, including all of § 11, can

also be omitted.) Finally, the short § B is intended as a showcase of the basic proof scheme, and can serve most particularly as an introduction to § 7.

2. The main arithmetic holonomy bound We begin with a discussion of the dimension bounds in their simplest case.

- 2.1. The algebraic case. Our solution [CDT21] of the “unbounded denominators” conjecture was based on the following dimension upper estimate on a certain Q(x)-linear space of algebraic functions. We called this type of result an arithmetic holonomy bound, and while our reason for this name remained obscure in [CDT21], we hope it should be vindicated by our present paper where we treat more general holonomic functions whose analytic continuations generate an infinite and nonsolvable monodromy group. Given a holomorphic mapping φ : D → C on some neighborhood of the closed unit disc D ⊂ C and taking φ(0) = 0 with |φ′(0)| &gt; 1, we established [CDT21, Theorem 2.1] the dimension upper bound


log+ |φ|µHaar log |φ′(0)|

dimQ(x) H(φ) ≤ e · T

(2.1.1)

on the Q(x)-linear span H(φ) of the Z x formal power series f(x) whose pullback f(φ(z)) also converges on a neighborhood of D. Here T is the unit circle, log+ |x| is defined to be max(0,log |x|), and µHaar is just the usual Haar measure on T, so that the integral in the numerator can equally be written as 0 1 max 0,log |φ(e2πit)| dt. Basic Remark 2.1.2. Suppose that f(x) is a power series which extends to a holomorphic function on a domain Ω ⊂ C containing the origin, of conformal mapping radius ρ(Ω,0) &gt; 1. (See the beginning of § 2.7 for a precise definition of conformal mapping radius.) By definition, there consequently exists a biholomorphic map φ : D → Ω with φ(0) = 0 and |φ′(0)| = ρ(Ω,0) &gt; 1. In turn, the holomorphy of f(x) on Ω means exactly that the pulled back power series f(φ(z)) ∈ C z converges on D. The bound (2.1.1) then implies that the Q(x)-vector space generated by f(x) ∈ Z x and its powers is finite dimensional (since the powers of f(x) also lie in H(φ)), and thus f(x) is algebraic (of some explicitly bounded degree). However, under these assumptions, one can already deduce the rationality of f(x) from the Borel–P´olya Theorem 1.2.4. So the bound (2.1.1) is more interesting when φ is not univalent. (We will eventually find that the Borel–P´olya theorem too will be completely subsumed into holonomy bounds finer than (2.1.1), such as the bound (2.2.4) below, which is due to Bost and Charles [BC22], and ultimately our main new holonomy bound (2.5.4) in this paper.)

A non-univalent example is as follows. Suppose that f(x) ∈ Z x can be analytically continued on any path from 0 in C avoiding both 0 and some fixed real number α &gt; 0. For example, take f(x) = (1 − 4x)−1/2 = 2nn xn, and α = 1/4. Then one can take φ to be any holomorphic function with φ(0) = 0 but which has no other preimages of either 0 or α. One such function is

φ(z) = αλ(z)

where λ is the modular λ function as given in (1.2.8). In this case, we have |φ′(0)| = 16α. Hence, if α &gt; 1/16, we deduce that f(x) is algebraic (with some degree explicitly bounded by (2.1.1) over Q(x)). This example is already due to Andr´e.

The paper [CDT21] is concerned with the case when α = 1/16, where there are infinitely many Q(x)-linearly independent algebraic examples including

1 + √1 − 16x 2 − 32x

∞

4n 2n

xn =

f(x) =

;

n=0

but also the algebraicity fails without any additional hypothesis, as can be seen from the hypergeometric example f(x) = ∞n=0 2nn 2xn, a case used in [And96] and further discussed in [And04, Appendix A]. We refer any further discussion of the algebraic case to [CDT21]. △

- 2.2. Denominators. For linear independence proofs, as suggested by the examples in § 1, we need holonomy bounds on functions in Q x rather than Z x . Indeed,


the holonomic coefficients of interest — such as η = L(2,χ−3) as our primary focus here — are conjecturally transcendental, and so any realization as numbers in a period matrix must necessarily involve a local system with an infinite global monodromy group. On the other hand, if P(x) ∈ Z x lies in a holonomic module H(φ) attached to some φ : D → C with φ(0) = 0 and |φ′(0)| &gt; 1, then (as noted previously) it would follow that P(x) is algebraic. The Grothendieck–Katz p-curvature conjecture [Kat72, And04] (proved by Katz in many of the cases that are of geometric origin) informally equates the infinitude of the global monodromy group of an integrable connection with the nonvanishing of the p-curvature operator — the local obstruction to integrability modulo p — for a positive density of the primes p. But we remind the reader that, even for an irreducible linear homogeneous ODE, a single Z[1/S] x solution does not imply vanishing of the p-curvatures; rather, a basis of Z[1/S] x1/h solutions does. As an example, the function A(x) ∈ Z x in Ape´ry’s argument (discussed in § 1) has integral coefficients but is not algebraic. To square this example with the remarks about P(x) above, remember that the holonomy bounds are never being applied to A(x) ∈ Z x itself, but rather to a (supposed for the contradiction!) Q-linear combination P(x) = B(x) − ηA(x) of A(x) and some other solution B(x) ∈ Q x of the same ODE. This second solution B(x) does indeed have denominators involving infinitely many primes.

From [FR17], we have a conjectural4 understanding of the denominator types of Taylor series P(x) = anxn ∈ Q x arising from G-functions: there should exist A ∈ N&gt;0, b ∈ Q&gt;0, and σ ∈ N such that

anAn+1[1,...,bn]σ ∈ Z ∀n ∈ N; (2.2.1) here and throughout our paper (as noted previously in the introduction), [1,...,n] is used to denote the lowest common multiple of the first ⌊n⌋ positive integers.

The most basic example is the G-function log(1 − x). It has the type (2.2.1) with A = 1, b = 1, and σ = 1, but that form can in this case clearly be improved: only an n is needed out of the [1,...,n] clearance, in reflection of the fact that

dx x − 1

log(1 − x) =

4This is an unconditional theorem for the case of G-functions that “arise from geometry,” based on the existence of an F-crystal structure at all but the finitely many primes of bad reduction, cf. [And89, § V app.]. One can also be more precise: if L(f) = 0 for some nonzero rth-order Fuchsian operator having for x = 0 local exponents rational numbers with denominators dividing b, then the denominators form of f may be taken as An+1[1, . . . , bn + b0]r−1 for some A ∈ N&gt;0 and b0 ∈ Z.

is an integral of an algebraic function. It turns out, cf. § 5, that it will ultimately be important to exploit such refinements from integrals. In any case, the necessity of at least the [1,...,bn] denominators forces us to venture outside of the proper5 scope of the theory of formal-analytic arithmetic surfaces [Bos20, BC22].

With the presence of denominators, for given holomorphic φ : D → C and parameters b ∈ Q≥0 and σ ∈ N, we define the holonomic module H(φ;b;σ) to be the Q(x)-linear span of all the formal functions of the form

∞

xn [1,...,bn]σ ∈ Q x , an ∈ Z ∀n ∈ N (2.2.2)

f(x) =

an

n=0

whose φ-pullbacks f(φ(z)) converge on D. The proofs in [CDT21, § 2] extend routinely to establish a first result in this direction:

log+ |φ|µHaar log |φ′(0)| − τ

dimQ(x) H(φ;b;σ) ≤ e · T

, (2.2.3) where τ := bσ and we now assume that φ has the conformal size |φ′(0)| &gt; eτ.

Unfortunately, the holonomy bound (2.2.3), which worked nicely in the asymptotic framework of [CDT21] where the absolute numerical coefficient was immaterial, is now far too crude to prove the irrationality of L(2,χ−3). It is then of interest to know the least possible value that may take the place of the constant e in the bound (2.2.3). Progress was made by Bost and Charles [BC22, Corollary 8.3.5] who, in the original σ = 0 case of [CDT21], established the finer bound by

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)|

T2

. (2.2.4)

In 2023, in response to our question about a similar dimension bound for the general holonomic modules H(φ;b;σ), Charles explained to us how their proof can be directly generalized to obtain

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − bσ

dimQ(x) H(φ;b;σ) ≤ T2

. (2.2.5)

This in particular implies (see, for example, Corollary 8.1.14) that the coefficient e in (2.1.1) and (2.2.3) can be taken down to the better constant 2. Bost and Charles’s work has been a major stimulus for our exploration of the applications to irrationality. Inspired by [BC22], but going outside of their framework of formalanalytic arithmetic surfaces and incorporating an idea of Perelli and Zannier [PZ84], we prove in § B the reduction e ⇝ 2 in (2.2.3). In § 7, we carry this further based on some of Bost and Charles’s results from [BC22] re-interpreted for analytic purposes into Bost’s prior method of evaluation heights, in order to generalize (2.2.4) and (2.2.5) to incorporate a refined denominator term; see Theorem 2.5.1 for a special case of our bounds from § 7. Our companion treatise [CDT24] of the irrationality of the 2-adic zeta value ζ2(5) explores these bounds in a wider context.

5A natural framework would be the construction and comparison of integrable connections over formal-analytic arithmetic varieties and their algebraizations. We do not attempt to get into such a concept in the present paper, apart from raising one specific finiteness problem in § 15.2, but we do hope to turn to it on another occasion.

- 2.3. A preview of the various holonomy bounds. The core of our present paper consists of refined holonomy bounds that improve (2.2.5) and unify the proof methods behind (2.2.3) and (2.2.4). One aspect of these bounds is to improve the τ = bσ term in (2.2.3); here the high-dimensional methods ultimately yield a more precise information, although the difference is invisible to all our applications in this paper. The other aspect is to carry out a more refined complex analytic estimate (see § 2.13.10 and § 2.13.13 for a summary of ideas) to further improve the double integral in (2.2.4); here the improvements are the same in the single variable as in the high-dimensional treatments. One technical novelty is a probabilistic input from large deviations theory which accommodates the e ⇝ 2 lowering in (2.1.1) even in the elementary multivariable framework of our original analysis in [CDT21, § 2]. This is established through a Diophantine approximation argument in d auxiliary variables, and the point of achieving the e ⇝ 2 coefficient improvement in precisely this way is that the high-dimensional geometric features of the d → ∞ asymptotic make an additional room for further independent improvements. The sharpest holonomy bound (Theorem 8.0.1) that we have in this paper is a product of the measure concentration feature in the high-dimensional evaluation module.


For the applications in this paper, including Theorems A and C, the finest improvement concerning the general denominators does not make a difference. We have two general simplified lines to these theorems. One is via Theorem 6.0.2 using the high-dimensional techniques in a basic Siegel lemma framework, but another is via Theorem 7.0.1 and alternatively Theorem 7.1.13 using single variable methods. (See § 1.3 for more details on the dependencies between different sections of this paper, and the various paths to Theorems A and C.) For the application to Theorem A, Theorem 7.0.1 gives the weakest passable bound (sufficient by only a narrow margin) compared to these two other theorems; while its “convexity refinement,” Theorem 7.1.10, gives a stronger bound than either of them. The proof of

- Theorem 7.0.1 is a direct combination of the work of Bost and Charles, together with our improvement of the τ = bσ term in a relatively simple setting (see Theo-


- rem 2.5.1; this simple setting allows us to get the optimal improvement of τ even without a high dimensional method), and a computation in § 5 to accommodate added powers of n in the denominator types (7.0.1).


To get the stronger bounds that handle Theorem A by a more comfortable margin, we use more refined complex analytic estimates to prove Theorems 6.0.2 and 7.1.6. In the case of the former, the large deviations input is used not only to reach the improvement of the denominators rate term τ, but also to obtain a replacement of the Bost–Charles double integral by a more elementary rearrangement integral6 which we introduce in § 2.4; the proofs here are fully independent of [BC22]. On the other hand, based on [BC22] and Theorem 7.0.1, we undertake a closer study of the optimal archimedean estimates for the heights of the evaluation maps in Bost’s slopes framework, and employ these improvements to prove Theorem 7.1.6. This is what we dub the improvement from convexity, a choice of terminology that refers to a classical theorem in the value distribution theory

6A rearrangement integral here refers to a more general set of functions than the log |φ| in

the integrand of 0 1 2t · (log |φ(e2πit)|)∗ dt. The latter, as we will see in § 8.1, is larger than the Bost–Charles double integral. In general, we replace the φ inside this integrand by a piecewise

weighted combination of the functions z  → φ(rz), using a suitable set of radii r that facilitate our refined complex analytic estimate.

of meromorphic functions: the Nevanlinna characteristic T(r,φ) of a meromorphic function φ is a convex increasing function of log r. Further, if we choose a certain heuristically optimal Hermitian structure on the evaluation module of auxiliary polynomials, the argument of Theorem 7.1.6 leads to a heuristically optimal bound which we formulate as Theorem 7.6.4, still using single variable methods. In the basic denominators capping such as we introduce already in Theorem 2.5.1 further down in this introduction, Theorem 7.6.4 is the same as Theorem 8.0.1 (cf. Remark 8.0.6), and we expect (cf. Remark 7.6.7) both to give a stronger bound than Theorem 6.0.2.

We proceed now to describe some of these basic improvements, and then state a first form of our new holonomy bounds.

- 2.4. Variants of the Nevanlinna growth characteristic. From the starting bound (2.2.3), on further pursuing [CDT21, Remark 2.3.3], the multiple variables naturally improve Nevanlinna’s growth characteristic term 0 1 log+ |φ(e2πit)|dt to


the manifestly smaller rearrangement integral 0 1 t · (log |φ(e2πit)|)∗ dt; here and throughout our paper, we follow the classical analysis custom to designate by

1

g∗(t) := inf

{P(x ∈ (0,1) : g(x) &gt; s) ≤ t} = inf

χg−1([s,∞)) dt ≤ t

s∈R

s∈R

0

(2.4.1) the increasing rearrangement of a measurable function g : (0,1) → R. (See Basic Remark 2.4.4.) This is the unique7 nondecreasing measurable function that has the same distribution function as g. We thus have

1

1

1

2t · g∗(t)dt =

max(g(s),g(t))dsdt, (2.4.2)

0

0

0

inviting a comparison to the Bost–Charles double integral term from (2.2.4). We will see in § 8.1 that the latter is always, and in practice only slightly, smaller than the former.

It is, however, the left-hand side of (2.4.2) that arises naturally in the probabilistic character of our new argument. For our discussion here it suffices to note the trivial inequality

- 1 2t·g∗(t)dt ≤


1

1

1

2max(g∗(t),0)dt =

2max(g(t),0)∗ dt = 2

max(g(t),0)dt

- 0


0

0

0

(2.4.3) for any measurable function g, and so in particular this recovers the e ⇝ 2 coefficient reduction from a genuinely high-dimensional perspective following [CDT21, § 2] which is in some sense an approach “orthogonal” to the single variable analyses of either [BC22] or § 7. (These latter approaches have an Arakelovian character, and carry their own and different refinement of the Nevanlinna growth characteristic, which in § 7.1.1 we dub the Bost–Charles characteristic.) Now the point is that the d → ∞ argument further allows for an analogous “denominator increasing rearrangements” improvement of the term τ = bσ in the extension (2.2.3) to Q x functions. Some such improvement is essential for all our proofs of Theorems A and C. We also do give a single variable treatment in § 7 of the main results of § 6.

7Up to functions vanishing outside of a set of measure zero. Some authors prefer to use the term nondecreasing rearrangement function.

The high dimensional method, on the other hand, leads to an even more precise bound in the denominators aspect, a refinement that could be useful in further developments or applications of our method.

Basic Remark 2.4.4. A basic way to understand the definition of g∗(t) in equation (2.4.1) is as follows. Assume that g(t) is a continuous (and hence bounded) function on [0,1]. If g(t) is monotonically increasing, then g∗(t) = g(t). For g(t) arbitrary, let gn(t) for n ≥ 1 denote the piecewise constant step function which takes the value g(k/n) on the interval Ik = [(k − 1)/n,k/n) for k = 1,...,n (extending the final interval In to include 1). The functions gn(t) converge uniformly to g(t) as n → ∞. Now let gn∗(t) denote the step function which is also constant in the n intervals I1, ..., In, except now taking the n respective values

{g(1/n),g(2/n),g(3/n),...g(n/n)}

rearranged in increasing order (hence the name). Then gn∗(t) is the increasing rearrangement of gn(t), and the functions gn∗(t) converge uniformly to g∗(t). △

- 2.5. Arithmetic holonomy bounds, basic form. Our first main result is the following simultaneous strengthening of all the holonomy bounds or arithmetic rationality or algebraicity criteria that we have explicitly stated so far.


- Theorem 2.5.1. Consider two positive integers m,r ∈ N&gt;0 and an m × r rect-


angular array of nonnegative real numbers b := bi,j 1≤i≤m,1≤j≤r, all of whose columns are of the form:

j+1,j = ··· = bm,j =: bj, ∀j = 1,...,r, for some uj ∈ {0,1,...,m}. Let

0 = b1,j = ··· = bu

j,j &lt; bu

σi := bi,1 + ... + bi,r, i = 1,...,m be the i-th row sum, and define

1 m2

τ(b) :=

m

1 m2

(2i − 1)σi = σm −

i=1

r

u2jbj ∈ [0,σm]. (2.5.2)

j=1

Further, consider a holomorphic mapping φ : (D,0) → (C,0) with derivative (conformal size) satisfying |φ′(0)| &gt; eσ

.

m

Suppose there exists an m-tuple f1,...,fm ∈ Q x of Q(x)-linearly independent formal functions with denominator types of the form

∞

xn [1,...,bi,1 · n]···[1,...,bi,r · n]

, ai,n ∈ Z, (2.5.3)

fi(x) =

ai,n

n=0

such that fi(φ(z)) ∈ C z is the germ of a meromorphic function on |z| &lt; 1, for all i = 1,...,m. Then we have the bound

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − τ(b)

m ≤ T2

. (2.5.4)

If, moreover, all functions fi are a priori assumed to be holonomic, the condition |φ′(0)| &gt; eσ

### can be relaxed to |φ′(0)| &gt; eτ(b).

m

With elementary methods based on the phenomenon of measure concentration in high dimensions, we prove directly in § 6 the following variant using the increasing rearrangement function:

1

2t · (log |φ(e2πit))∗ dt log |φ′(0)| − τ(b)

log (max(|φ(z)|,φ(w)|) µHaar(z)µHaar(w) log |φ′(0)| − τ(b)

m ≤ T2

0

=

. (2.5.5)

To highlight the similarity of τ(b) with the increasing rearrangement function that emerges from a simple probabilistic consideration, let us note (writing σ0 := 0) that the weighted average in (2.5.2) can be expressed in a form rather similar to (2.4.2):

m

m

i/m

1

2t ·

(σi − σi−1)χ[0,i/m](t) dt. (2.5.6)

τ(b) =

σi

2tdt =

(i−1)/m

0

i=1

i=1

Noting the monotonicity of the step function mi=1(σi−σi−1)χ[0,i/m](t), our requirement that b is column-wise nondecreasing serves as the counterpart for denomi-

nators of the increasing rearrangement function (log |φ|)∗. As remarked above, we will see in § 8.1 that the Bost–Charles integral in (2.5.4) can be tightly majorized

- by 0 1 2t · (log |φ(e2πit)|)∗ dt, with the effect that the bound (2.5.4) implies the bound (2.5.5). For either of the rearrangement integrals (2.5.5) and (2.5.6), the inte-


gration weight 2t arises as the cumulative distribution function of ([0,1],µLebesgue). One mechanism for both these improvements over (2.2.3) is held by the concentration of measure phenomenon § 4; it is explained in § 6.1.

For the rather rudimentary shape of the denominator type form (2.5.3) in our statement of Theorem 2.5.1, a single variable proof is nevertheless also possible, as we discover with the slopes method in § 7.3. In that context, both the denominators rate term τ(b) and the Bost–Charles double integral term in (2.5.4) emerge from the computation of the covolume of the Euclidean lattice of auxiliary polynomial functions chosen in the usual Diophantine analysis proof scheme: the former as the minimizer of a multivariable quadratic form arising from a basic template sought for the integral structure, and the latter as the “infinite part” based on a combination (due to Bost and Charles [BC22, § 5]) of the Poincar´e–Lelong formula in complex analysis and the arithmetic Hilbert–Samuel formula in Arakelov theory.

- 2.6. Siegel’s G-functions. As discussed above, Theorem 2.5.1 has a crude qualitative corollary which we may read as an arithmetic holonomicity criterion. It is due to Andr´e [And89, § VIII 1.6] (where the set of places V in loc. cit. must be assumed to be finite); in a slightly different context, the first holonomicity result of such a kind is probably the one discovered by Perelli and Zannier [PZ84, Thm.


- 1 B].


Corollary 2.6.1. If a formal function f ∈ Q x has rational coefficients of the form

∞

xn [1,...,b1n]···[1,...,brn]

, an ∈ Z (2.6.2)

f(x) =

an

n=0

and admits an analytic mapping φ : (D,0) → (C,0) with conformal size |φ′(0)| &gt; eb

- 1+...+br and such that the composite function germ f(φ(z)) ∈ C z is the germ of


a meromorphic function on D, then f(x) is a holonomic function: there exists a nonzero linear differential operator L with Q[x]-coefficients that satisfies L(f) = 0.

In this paper, we will exhibit and exploit such f ∈ Q x whose holonomicity can be recognized by this criterion. The special form of the denominators (2.6.2) then situates us more specifically into the context of Siegel’s theory of G-functions; in particular, see Remark 3.2.12 for a discussion, the linear differential operator L can a posteriori be taken to be of the Fuchsian class with only regular singular points and with rational exponents [DGS94, III 6.1, VII 2.1, and VIII 1.5]. A major open question, which is closely related to the discussion of § 15.2 with implications to irrationality proofs and effective Siegel integral points problems, is to control the possible apparent singularities of the linear differential operator L in a minimalorder inhomogeneous ODE L(f) ∈ Q[x].

Basic Remark 2.6.3. A simplest example is f(x) = log(1−x), with type given by (b1,...,br) = (1) and minimal differential operator L := (1 − x)(d/dx)2 − (d/dx), varying holonomically on the domain Ω = C ∖ {1} to define a rank-2 local system

SpanC 1,log(1 − x) on Ω with monodromy the infinite cyclic group generated by the unipotent matrix

1 0 −2πi 1

T :=

.

This expresses the fact that the analytic continuation process T — the local monodromy operator — for log(1 − x) under the counterclockwise direction along a simple closed loop encircling the singularity {1} leaves f1 := 1 invariant but adds to f2 := log(1 − x) the period −2πi times f1:

Tk(log(1 − x)) = log(1 − x) − 2πik, Tk(1) = 1.

This holonomic example is furthermore recognized as a case of the holonomicity criterion Corollary 2.6.1, for instance with the multivalent choice φ(z) := 1 − e−Rz for any R &gt; e, or the multivalent choice φ(z) := λ(z) with |φ′(0)| = 16 &gt; e, or the univalent choice φ(z) := 4z/(1 + z)2 with |φ′(0)| = 4 &gt; e.

In Theorem 2.5.1, the denominators type is captured by the 2 × 1 matrix b =

- (0,1)t, with τ(b) = (1 · 0 + 3 · 1)/22 = 3/4. For the choice φ(z) := 4z/(1 + z)2, the holonomy quotient is log 4/(log 4 − 3/4) ≈ 2.1787, an upper bound on the dimension m = 2 of this local system. △


In § 11, we will make a thorough study of Zagier’s holonomic functions [Zag09] that endow the numbers ζ(2) and L(2,χ−3) similarly as periods in a much more complicated local system spread over the domain Ω = C ∖ {0,1/9,1} ∼= H/Γ0(6). For this local system, which emerged from analyzing the form of the recursion from Ape´ry’s ζ(2) irrationality proof [Ape79, Coh78, vdP79] and is based on the theory of Eichler integrals, we will now have the main integrality type xn/[1,...,n]2. We will then reduce the Q-linear independence problem of 1,ζ(2),L(2,χ−3) to a Diophantine analysis problem on the nonexistence of a G-function of the type xn/[1,...,n]2 and with certain analytic properties: specifically, our task becomes to prove that Zagier’s local system cannot contain a nonzero Q x element which is regular — overconvergent — at the singularities {0,1/9}.

A direct application of (2.5.4), see § 2.11 further down in this section, suffices for proving the irrationality of the mixed period

log 3 3√3

L(2,χ−3) − π

= L(2,χ−3) − L(1,χ−3)log 3.

(Another irrationality result for a mixed period is Beukers’s proof [Beu87, Thm 4] using modular forms that ζ(3)−5√5L(3,χ5) ∈/ Q(√5).) For the irrationality proof of the pure L(2,χ−3), as discussed in § 2.3, we need an even finer result than this to also take into account the integrals of the functions. These more elaborate versions of Theorem 2.5.1 (including Theorems 6.0.2, 7.0.1, 7.1.6, and 7.1.13) are deferred to § 6 and § 7 below where they are proved. The particular application to Theorem A is fairly delicate, and among the many local systems generating ζ(2) and L(2,χ−3) among their holonomic coefficients, the choice that ends up working for us is highly reducible (although with nonsolvable monodromy) and involves integrations that lead to denominators essentially8 of the form n[1,...,2n]2.

- 2.7. Univalent holonomy bounds and an arithmetic characterization of the logarithm. We now consider the specialization of Theorem 2.5.1 to the setting where the map φ is univalent. We remark that although, for general φ, we have various improvements of Theorem 2.5.1, such as Theorems 7.1.6 and 7.6.4 (assuming e in loc. cit. is 0), in the case of univalent φ, all these reduce to the same Theorem 2.7.1 below.


For Ω ⊂ C a contractible domain containing 0, the Riemann mapping theorem supplies a biholomorphic map φ : D −→≃ Ω with φ(0) = 0, which by Schwarz’s lemma is uniquely defined up to pre-composing by a circle rotation. That makes the absolute value |φ′(0)| ∈ (0,∞] well-defined; we denote it by ρ(Ω,0) and call it the conformal mapping radius of the pointed contractible domain (Ω,0). The holomorphic mapping φ : D → C is said to be univalent if it is biholomorphic onto its image, or equivalently, if φ : D → C is injective.

- Theorem 2.7.1 (Univalent holonomy bound). Under the notations and assumptions of Theorem 2.5.1, consider Ω ⊂ C a contractible domain with 0 ∈ Ω and having a conformal mapping radius ρ(Ω,0) &gt; eτ(b). For any m-tuple of Q(x)linearly independent formal functions of the type (2.5.3) and meromorphic in Ω, the following holonomy bound holds:


log ρ(Ω,0) log ρ(Ω,0) − τ(b)

m ≤

.

Proof. This follows directly from Theorem 2.5.1. The point to observe is that the Bost–Charles double integral term satisfies the inequality

log |φ(z) − φ(w)|µHaar(z)µHaar(w) ≥ log |φ′(0)|,

T2

with equality if and only if φ : D → C is univalent on the open disc. To see this, simply observe that the univalence is equivalent to having the bivariate holomorphic function

φ(z) − φ(w) z − w

= φ′(0) + O (|z| + |w|) ∈ O(D2)

8More precisely, of the form n[1, . . . , 2n + 3]2, but this can more or less be treated as having the shape n[1, . . . , 2n]2, by Remark 6.0.12.

to be nonvanishing throughout the unit polydisc. Hence the function G(z,w) := log

φ(z) − φ(w) z − w

: D2 → R ∪ {−∞}

is plurisubharmonic, and harmonic if and only if φ is univalent. Both claims now follow upon remarking that G(0,0) = log |φ′(0)| while

log |φ(z) − φ(w)|µHaar(z)µHaar(w),

G(z,w)µHaar(z)µHaar(w) =

T2

T2

log |z−1w| µHaar(z)µHaar(w) = 0. □ We note the following application of Theorem 2.7.1 to the logarithm function,

by the basic integral T

2

which is the example of Basic Remark 2.6.3.

- Theorem 2.7.2. Suppose f(x) = ∞n=0 anxn ∈ Q x is a power series such that:


- (1) [1,...,n]an ∈ Z for all n ∈ N.
- (2) f(x) is holomorphic on C ∖ [1,∞).


Then

f(x) = Q0(x) + Q1(x)log(1 − x) for some rational functions Q0,Q1 ∈ Q x,

1 1 − x ⊂ Q(x).

We view Theorem 2.7.2 as an arithmetic characterization of the logarithm function.

Proof. We consider the contractible domain Ω := C ∖ [1,∞), of conformal mapping radius ρ(Ω,0) = 4 with the Riemann map φ(z) = 4z/(1 + z)2. Applying Theorem 2.7.1 with m = 3,r = 1, and b = (0,1,1)t with τ(b) = 8/9, the numerology

log 4 log 4 − 8/9

= 2.787050... &lt; 3 (2.7.3)

proves that there is no third such function Q(x)-linearly independent from the two known examples f1 = 1 and f2 = log(1 − x) for the type (2.6.2) with (b1,...,br) = (1) and analytic on Ω = C ∖ [1,∞). This means that all such examples are of the form Q0(x) + Q1(x)log(1 − x) with Q0(x),Q1(x) ∈ Q(x).

At this point, we know that f(x) is regular (holomorphic) on C ∖ [1,∞) ∩ Q , and that every point x ̸= 1 in C is at worst a meromorphic pole of f(x). It remains to prove two things:

- (i) Q0(x) and Q1(x) are from the subring Q x, x1, 1−1x of Q(x).

- (ii) It is impossible to have Q0(x),Q1(x) ∈ Q[x,1/x] without having both Q0(x),Q1(x) ∈ Q[x].


Indeed, (ii) gives what we want assuming (i) and upon changing f(x) to (1−x)kf(x) with a sufficiently high power k ∈ N to clear the (1 − x) denominators from Q0(x) and Q1(x).

We first prove (ii). Suppose Q0(x) and Q1(x) are not both in Q[x]. If Q1(x) ∈ Q[x] ⊂ (1/x)Q[x],

then Q1(x)log(1−x) is holomorphic at x = 0, but then Q0(x) = f(x)−Q1(x)log(1− x) is also holomorphic at x = 0 and then Q0(x) ∈ Q[x]. Hence we may assume that Q1(x) ∈ Q[x,1/x]∖Q[x]. After multiplying f(x) by the correct power of x and

a suitably divisible positive integer, we may assume that Q1(x) ∈ Z[x] + Z · x−1 ∖ Z[x] and Q0(x) (which is now holomorphic by the argument above) lies in Z[x,1/x] and hence also in Z[x], and still with the denominator property (1) in place. In turn, upon subtracting from f(x) a suitable element of Z[x] + log(1 − x)Z[x], we are left with analyzing the case

q1 log(1 − x) x

f(x) =

with q1 ∈ Z ∖ 0. But then the xp−1 coefficient of f(x) is equal to q1/p, which, when p &gt; |q1| is a prime, is not of the required form (1). This completes the reduction step (ii).

We now consider (i). Suppose for contradiction that the rational functions Q0(x)

and Q1(x) are not from the subring Q x, x1, 1−1x ; then at least one of them will have a pole α ∈ Q ∖ {0,1}.

Fix a complex embedding Q → C, and consider firstly the case that α ∈/ (1,∞) for at least one of the poles of Q0(x) or Q1(x). In that case, our assumption that f(x) is holomorphic at α implies that

, Q1(x) = −U(x) (x − α)k

V (x) (x − α)k

Q0(x) =

with some positive integer k ∈ N&gt;0 and some rational functions U,V ∈ Q(x) regular and nonzero at x = α. Setting x = α in the equation

(x − α)kf(x) = V (x) − U(x)log(1 − x) yields a nontrivial vanishing combination V (α)−U(α)log(1−α) = 0 with nonzero algebraic number coefficients U(α),V (α) ∈ Q×. But this contradicts the Hermite– Lindemann–Weierstrass theorem on transcendental values of the function log(1−x) on Q ∖ {0,1}.

It remains to handle the case that all poles α ̸= 0,1,∞ of Q0 and Q1 belong to α ∈ (1,∞) ∩ Q, and that this set of poles is nonempty. Here, our f ∈ O(C ∖ [1,∞)) holomorphy condition does not rule out a meromorphic pole at x = α, and we need a different argument. As the set of poles in consideration is stable under Gal(Q/Q), our assumption implies that all Galois conjugates of α lie in

- (1,∞) ∩ Q. We then deduce from the product formula that there is a prime p and


a choice of a pole α ∈ Q ∩ Cp lying within the open disc |x|p &lt; 1. Then we get the same contradiction p-adically, upon citing9 Mahler’s theorem [Mah19a] on the transcendence of all convergent values of the p-adic exponential function at nonzero algebraic arguments; which is equivalent to the transcendence of all values of the p-adic logarithm function log(1 − x) at the algebraic points of the punctured open unit disc 0 &lt; |x|p &lt; 1. □

- Remark 2.7.4. Theorem 2.7.2 and its proof also holds with, for example, (1) relaxed to the form


1 100

n ;

1,..., 1 +

9The p-adic counterpart of the full Hermite–Lindemann–Weierstrass theorem on the algebraic independence of special values of the exponential function is a well-known and still-unresolved conjecture. We refer to Nesterenko’s work [Nes08], for partial results, and [Nes19, § 2.4], for an overview of the subject and an introduction to Mahler’s argument.

but then with the weaker conclusion Q0,Q1 ∈ Q[x,1/x,1/(1 − x)] from step (i) alone, where indeed 1/x can no longer be removed, as instanced by the function f(x) = 100! · log(1 − x)/x. Here the constant 1 + 1/100 could equally be replaced by any element of (1,(3log 2)/2) = (1,1.03972...). △

- Remark 2.7.5. In the conclusion of Theorem 2.7.2, we can completely characterize

the possible Qi(x). Namely, f(x) = Q0(x)+Q1(x)log(1−x) has the required form if and only if the following two conditions hold:

- (1) Q1(x) ∈ Z[x,1/(1 − x)].
- (2) Q0(x) lies in the Z[x,1/(1−x)]-module generated by xn/[1,...,n] for each n


— equivalently, generated by xq/q for each prime power q. This gives the full description by generators and relations of the (infinite) Z[x,1/(1− x)]-module of solutions in Theorem 2.7.2.

It is plain that these conditions yield the requirements of Theorem 2.7.2. To prove the converse, consider an f(x) = Q0(x)+Q1(x)log(1−x) in the theorem. The conclusion for Q0(x) is clear once we establish the conclusion for Q1(x). Without loss of generality (after multiplying by a power of (1 − x)), it suffices to show that if Qi(x) ∈ Q[x], then Q1(x) ∈ Z[x]. If Q1(x) ∈/ Z[x], then there exists a prime p and a monomial q1,mxm of Q1(x) such that the p-adic valuation valp(q1,m) &lt; 0 is negative and minimal amongst the p-adic valuations of all coefficients of Q1(x). But now, if pr &gt; deg(Q0(x)),deg(Q1(x)), it is easy to check that the p-adic valuation of [1,2,...,n]an is negative for n = pr +m and an the coefficient of xn in f(x). △

- Remark 2.7.6. The resort to the Hermite–Lindemann–Weierstrass theorem and Mahler’s (partial) p-adic analog is not accidental in the proof of Theorem 2.7.2. In fact, reversing the logic at least in part, the statement of the theorem implies, for example, the irrationality of log(1 − 1/n) for all integers n ∈ Z ∖ {1}; for if this (archimedean) logarithm took a rational value p/q, then


log(1 − x) − log(1 − 1/n) 1 − nx ∈ Q x ∩ O (C ∖ [1,∞))

q log(1 − x) − p 1 − nx

= q

f(x) :=

would meet the integrality and holomorphy constraints in Theorem 2.7.2, but the rational functions Q0(x),Q1(x) ∈ Q(x) in the expression f(x) = Q0(x)+Q1(x)log(1− x) would be singular at x = 1/n, and thus definitely not from the ring Q x, 1−1x . We shall return to this type of issue in § 15.2. △

- 2.7.7. Theorem 2.7.1 as a refinement of the Borel–P´olya–Zudilin rationality criterion. We make three remarks about Theorem 2.7.1. First, in the discussion in Basic Remark 2.1.2 we do indeed recover the more precise rationality statement in the original Borel–P´olya theorem, for we can have τ(b) = τ(0) = 0 in that setting. Second, on a given simply connected domain Ω ∋ 0 of the complex plane with conformal mapping radius ρ(Ω,0) &gt; 1, all transcendental Q x formal function germs with a denominator type of the form


∞

xn [1,...,b1n]···[1,...,brn]

, an ∈ Z, (2.7.8)

f(x) =

an

n=0

must meet a denominator type gap b1 + ... + br ≥ (2/3)log ρ(Ω,0). (2.7.9)

If there are at least m ≥ 2 such Q(x)-linearly independent functions, the coefficient 2/3 in (2.7.9) improves to m/(m + 1).

Finally, in the most basic situation of all taking Ω to be a round disc |x| &lt; R of a radius R &gt; eσ centered at 0 (as considered by Ap´ery, except that now like Borel — we assume meromorphy rather than holomorphy), we explain how Theorem 2.7.1 implies that f(x) ∈ Q(x). Applying Theorem 2.7.1 directly, we deduce to start with that the corresponding Q(x)-vector space H generated by such functions is finite dimensional, and in particular consists of holonomic functions. However, if f(x) = anxn ∈ Q x is meromorphic on Ω, then, with ζ = e2πi/m, so are the twists

m−1

1 m

f(ζix)ζ−ik = amn+kxnm+k,

i=0

and those have the same denominator type as f(x). It follows that H is preserved by x  → ζx for any m. The (non-apparent) singularities of the corresponding differential equation cannot be invariant under all these rational rotations unless they are a subset of {0,∞}. But this implies that any such f(x) must be meromorphic on C, and (after clearing denominators) we may apply Theorem 2.7.1 again, taking now R to be arbitrarily large, to deduce that dimQ(x) H = 1. (Note that there do exist finite-dimensional Q(x)-vector spaces of dimension greater than 1 which are generated by Z x holomorphic functions on D and are invariant under x  → ζx for all rational rotations; for example, the Q(x)-vector space generated

- by 1 and f(x) = xn!. The latter, of course, is non-holonomic.) We can summarize the three remarks by the following refinement of the Borel–


P´olya rationality criterion, and also of Zudilin’s determinantal criterion [Zud17].

- Theorem 2.7.10. Consider a contractible open domain Ω ∋ 0 in the complex plane and a formal power series of the arithmetic type


∞

xn [1,...,b1n]···[1,...,brn]

, an ∈ Z, ∀n ∈ N, (2.7.11)

f(x) =

an

n=0

which is the x = 0 germ of a meromorphic function on Ω. Suppose that either

- (i) Ω is a round disc |x| &lt; R of a radius R &gt; exp(b1 + ... + br); or else that
- (ii) the conformal mapping radius ρ(Ω,0) of Ω at the origin exceeds


3 2

(b1 + ... + br) . Then f(x) ∈ Q(x) is the Taylor expansion of a rational function. □

exp

- 2.8. Arithmetic characterizations beyond the logarithm. In light of Theorem 2.7.2, it is natural to inquire of arithmetic characterizations of other basic transcendental functions in terms of their domains of analyticity and the arithmetic behavior of their power series. In view of Belyı˘’s theorem [BG06, § 12.3], a natural place to start is (as in Theorem 2.7.2) with power series that can be analytically continued as multivalued holomorphic functions along all paths in P1 ∖ {0,1,∞}. Going further than the denominator type [1,...,n] of Theorem 2.7.2 requires to use a multivalent map φ, but there is still a local univalence input, discussed in § 2.9 and formalized in § 9.0.12 and Corollary 9.0.19, which is essential for our approach to irrationality proofs.


In any case, if τ = τ(b), a necessary condition for our methods to have any hope of applying is that |φ′(0)| &gt; eτ. A theorem of Carath´eodory [Car54, (412.8) on page 198] shows that |φ′(0)| ≤ 16 for all holomorphic maps φ : D → C ∖ {1} subject to φ−1(0) = {0}, with equality holding if and only if φ(z) = λ(cz) with |c| = 1. Hence, in this setting, it is necessary that λ′(0) = 16 &gt; eτ (see § 2.9 for details on why the specific assumptions in Carath´eodory’s theorem is relevant). This necessary condition is certainly met by τ = 2. In particular, Corollary 2.6.1 implies that the Q(x)-vector space of type [1,...,n]2 functions holonomic on P1∖{0,1,∞} is finite dimensional. As we shall explain below, our method of proof for both Theorems A and C can be summarized as making a sufficient way towards the determination of that finite-dimensional space.

Conjecture 2.8.1. The following conditions on a formal power series f(x) = ∞ n=0 anxn ∈ Q x convergent in |x| &lt; 1 are equivalent:

- (1) f(x) is analytically continuable as a holomorphic function to C∖[1,∞), and furthermore as a meromorphic function along all paths in P1 ∖ {0,1,∞}; and there is an M ∈ N&gt;0 such that [1,...,n]2an ∈ M−1Z for all n ∈ N.
- (2) There are rational functions Q0,...,Q4 ∈ Q x,


1

1 − x ⊂ Q(x) with f(x) = Q0(x) + Q1(x)log(1 − x) + Q2(x)log2(1 − x) + Q3(x)Li2(x)

x

log (1 − t) t√1 − t

Q4(x) √1 − x

+

dt.

0

Here, Li2(x) := − 0 x log(1−t)dlog t = ∞n=1 xn/n2 is the standard dilogarithm function branch, and the hypothetical solution space is discussed in more depth in § 10.1. One should compare this conjecture to Theorem 2.7.2. In either case, one may consider a bipartite approach. The first part is to devise a setup in Theorem 2.5.1 that proves the finite-dimensionality of the Q(x)-vector space of such functions; the second part is to give a bound for this space which coincides with the number of known functions. The fact that 16 &gt; e (respectively 16 &gt; e2) establishes the first claim in either case. In the second case, however, the best bound on the dimension we can currently establish is 9 rather than 5 (see Remark A.5.2 and Equation A.5.3). Ruling any possible further functions out remains a difficult problem currently beyond the reach of our methods in this paper.

- Remark 2.8.2. Similarly to Remark 2.7.6, the Q[x,1/(1 − x)] refinement contains, like a hidden particular clause in this form of Conjecture 2.8.1, the Q-linear independence of the x = 1/n special values of the five functions 1, log(1 − x),


log2(1 − x), Li2(x), and √11−x 0 x log(1t√1−−tt) dt in the statement of the conjecture, for every n ∈ Z ∖ {0,1}. If for example Li2(1/n) ∈ Q, then the point is that the function

Li2(x) − Li2(1/n)

1 − nx ∈ O(C ∖ [1,∞)) ∩ Q x meets all the conditions in (1) of the conjecture, but it is manifestly not contained in the solution Q[x,1/(1 − x)]-module prescribed by (2).

f(x) :=

For all |n| ≥ N0, where N0 is some (large, explicitly computable) number, the Q-linear independence of the x = 1/n special values of those five functions follows as a very particular case of the general Theorem 15.1.3 from the theory of special values of G-functions. For the dilogarithm function, the first such result was proved

already by Maier [Mai27, § 8], in a work that foreshadowed (and directly inspired) Siegel’s 1929 paper [Zan14]. The irrationality Li2(1/n) ∈/ Q has at present only been proved [Hat93, RV05, RV19] for n ∈/ {−4,−3,−2,2,3,4,5}. The issue is discussed further in § 15.2. △

In the main spirit of our paper, one could even ask for variations of Conjecture 2.8.1 that allow for further (possible) singularities in the convergence disc |x| &lt; 1 of the original branch f(x), for example:

Question 2.8.3. Do the conclusions of Conjecture 2.8.1 still hold if the meromorphic continuability on P1 ∖ {0,1,∞} in condition (1) is relaxed to a meromorphic continuability on P1 ∖ {0,δ,1,∞}, for some δ ∈ [−1/2,1/2]?

In particular, for a power series f(x) ∈ Q x convergent on |x| &lt; 1 and defining holonomic functions on P1 ∖ {0,δ,1,∞} of the denominators type condition an[1,...,n]2 ∈ Z, where δ ∈ [−1/2,1/2] is an arbitrary fourth puncture, does f(x) automatically extend through that fourth puncture x = δ to define a holonomic function on P1 ∖ {0,1,∞}?

While these questions seem rather awkward for our method of rational holonomy bounds as developed in this paper, we are able to fully resolves a sub-problem intermediate in difficulty between Theorem 2.7.2 and Conjecture 2.8.1, namely when the denominator type has the form [1,2,...,n][1,2,...,n/2], that is “a case of τ = 3/2” where the first new function after log(1−x) pops out, namely, the function log2(1−x). Here Conjecture 2.8.1 becomes the δ = 0 case of the following theorem, responding affirmatively to Question 2.8.3 for the subcase of [1,...,n][1,...,n/2] types:

- Theorem 2.8.4. Suppose f(x) = ∞n=0 anxn ∈ Q x has [1,...,n][1,...,n/2]an ∈ Z for all n ∈ N, is holomorphic in C ∖ [1,∞), and is analytically continuable as a meromorphic function along all paths in P1 ∖ {0,δ,1,∞}, for some δ ∈ (−∞,1).


Then

f(x) = Q0(x) + Q1(x)log(1 − x) + Q2(x)log2(1 − x) (2.8.5) for some rational functions of the form Q0,Q1,Q2 ∈ Q x, 1−1x ⊂ Q(x).

In particular,

f(x) continues analytically as a meromorphic function along all paths in P1 ∖ {0,1,∞}.

(∗)

Some immediate applications of part (∗) of Theorem 2.8.4 to Q-linear independence proofs are treated in § 2.11.12 further down in this introduction, as a proof-of-concept for our method. It is there that (∗) is proved, as an application of Theorem 2.5.1. To conclude the full Theorem 2.8.4 requires a subtler holonomy bound and it is carried out in § 6.8.

- 2.9. Overconvergence and univalent leaves. We now turn to the basic mechanism for irrationality proofs by extending the method of Ap´ery limits. We will follow this in § 2.10 with some explicit examples, and in § 2.11 with a proof-ofconcept application to some new Q-linear independence proofs.


Consider Σ ⊂ DR := {x ∈ C : |x| &lt; R} a discrete subset of the open complex disc of radius R ∈ (0,∞] (possibly including the disc center x = 0), and f(x) ∈ C x a holomorphic function germ at the center point that continues analytically as a

holomorphic function along all paths in DR ∖ Σ. Let us define the subset Σ+f ⊂ Σ, to necessarily include 0 if 0 ∈ Σ, to consist of those β ∈ Σ for which the radial analytic continuation of f(x) ∈ C x from x = 0 towards x = β remains bounded. We say that the power series f(x) is overconvergent at Σ+f and extends to DR∖Σ as a multivalued holomorphic function. Then the radius of convergence of the initial power series germ f(x) ∈ C x is equal to minβ∈({R}∪Σ)∖Σ+

|β|. The following trivial lemma is crucial for our approach to Theorems A and C; we note that this type of statement on compatibility with integrations becomes completely false if we replace holomorphic by meromorphic everywhere in the previous paragraph.

f

Lemma 2.9.1. There is an equality Σ+ x

0 f(t)dt = Σ+f .

Given now a holomorphic mapping φ : D → DR with φ(0) = 0, we can apply the same notion to the pulled-back power series f(φ(z)) ∈ C z , which is a z = 0 holomorphic function germ that extends to D ∖ φ−1(Σ) as a multivalued holomorphic function. In general, there is no relationship between the overconvergence sets

Σ+f ⊂ Σ ⊂ DR and φ−1(Σ) +φ

∗f ⊂ φ−1(Σ) ⊂ D for f and φ∗f. But suppose there is a contractible open neighborhood 0 ∈ Ω ∈ D on which

φ|Ω : Ω −→≃ φ(Ω) is univalent and, therefore, a conformal isomorphism onto the image open neighborhood φ(U) ∋ 0. Assume furthermore that φ−1(0) = {0} and

that each point in φ(Ω) ∩ Σ+f has exactly one pre-image under the analytic map φ, that is:

φ−1 φ(Ω) ∩ Σ+f ⊂ Ω. Then, in particular, f(φ(z)) is holomorphic on at least Ω:

φ−1 (Σ) ∩ Ω +φ

∗f = φ−1 Σ+f ∩ Ω = φ−1 Σ+f ∩ φ(Ω) . (2.9.2) This is the univalence input we alluded to. If now, in addition, φ(D) ∩ Σ = Σ+f ∩φ(Ω), it follows at once that the multivalued holomorphic function f(φ(z)) on D ∖ φ−1(Σ) = D ∖ φ−1 Σ+f ∩ φ(Ω) = D ∖ φ−1 (Σ) ∩ Ω +φ

∗f is in fact a (singlevalued) holomorphic function on the whole disc D, that is a convergent power series on that disc.

We summarize the basic property that we just proved:

Proposition 2.9.3. Let f ∈ C x be a holomorphic function germ which extends

- as a multivalued holomorphic function on the Riemann surface P1 ∖ Σ, for some finite set of punctures Σ on the Riemann sphere. Consider a disjoint partition Σ = Σ0 ⊔ Σ1, a holomorphic map φ : D → P1 ∖ Σ1 that takes φ(0) = 0, and a contractible open neighborhood 0 ∈ Ω ⊂ D on which φ restricts as a univalent


map (equivalently: φ|Ω : Ω −→≃ φ(Ω) is a conformal isomorphism). We assume that φ−1 Σ0 ⊂ Ω and that f ∈ O(φ(Ω)) is holomorphic on φ(Ω).

Then, the pulled-back germ f(φ(z)) ∈ C z converges on the full disc D.

- Remark 2.9.4. The assumptions on the triple (φ,Ω,Σ) in Proposition 2.9.3 can alternatively, and slightly more succinctly, be summarized by having a holomorphic mapping φ : (D,0) → (C,0) that restricts univalently on the contractible open neighborhood Ω ∋ 0, and such that φ−1(Σ) ⊂ Ω for the finite puncture set Σ. We chose the formulation with Σ = Σ0 ⊔ Σ1 to highlight the practical presence of universal maps φ when the singularity type (Σ0,Σ1) is given but the open neighborhood Ω ∋ 0 is kept unspecified.


- 2.9.5. The modular lambda map. In this general context, the significance of the modular lambda map (1.2.8) is in the observation that φ(z) := λ(z) is the universal map in Proposition 2.9.3 for the case Σ0 = {0} and Σ1 = {1,∞} (upon keeping fluid the choice of an unspecified open neighborhood Ω ∋ 0). Its derivative λ′(0) = 16 therefore maximizes the conformal size of any such map. This can be considered (see Remark 2.11.3 for a direct connection) as the multivalent analog of the role of the domain Ω = C ∖ [1,∞) and the Koebe map φ(z) = 4z/(1 + z)2 in the proof of Theorem 2.7.2. Concretely, if f(x) ∈ C x continues analytically along all paths as a holomorphic function on P1 ∖ {0,1,∞} (an example is any balanced hypergeometric series), then f(λ(z)) ∈ C z converges on the open unit disc z ∈ D. A basic illustration is the classic Jacobi formula

∞

n=0

2n n

2 λ(q) 16

n

=

∞

n=0

qn

2

2

,

where the holonomicity in x = λ(q) is an expression of the Picard–Fuchs ODE for the de Rham cohomology of the Legendre elliptic curve over

Y (2)C = SpecC[x,1/x,1/(1 − x)].

Our proof of Theorem A will involve a similar expression § 11.1 of the Picard–Fuchs ODE over the modular curve

Y0(6)C ∼= SpecC[x,1/x,1/(1 − x),1/(1 − 9x)], in which ζ(2) and L(2,χ−3) emerge as the Eichler periods.

- 2.10. First irrationality proofs. In Remark 2.8.2 on Conjecture 2.8.1, we observed that the prescribed Q[x,1/(1 − x)]-module has direct irrationality implications on special values at points of the form x = 1/n. However, the method of our present paper only addresses Q(x)-vector spaces in the framework of Theorem 2.5.1, but not their integral structures over finitely generated Q-algebras intermediate between Q[x] and Q(x). We now explain how even the cruder Q(x)-form of Conjecture 2.8.1 (as enhanced by Question 2.8.3) casts a method for establishing irrationality proofs. These are now in the form of Ap´ery limits, as opposed to the straight special values of the functions in the relevant holonomic module.


The following expands upon what we have already discussed in the introduction. The ideal situation is as follows. Given an interesting period η, one writes down a holonomic function f(x) with coefficients in Q(η). Assuming for the contradiction that η ∈ Q and hence f(x) ∈ Q x , this function (together with its derivatives) provides a space of holonomic functions of some explicit denominator type and dimension over Q(x). In addition, depending on the circumstances, there will also exist other known functions in this space. Considerations of monodromy (or otherwise) typically allow one to show that this space of known functions is Q(x) (and even C(x))-linearly independent from the functions coming from f(x). If the lower bound coming from the span of such functions exceeds the upper bounds from our theorem, we obtain the desired irrationality of η.

Consider, for instance, our task to establish the Q-linear dependence 1,ζ(2), and L(2,χ−3). The ideal scenario would be to use a putative Q-linear dependence to write down such an f(x) with denominators of type τ = [1,2,...,n]2 which extends holomorphically along all paths in P1 ∖ {0,1,∞}, but such that f(x) is not in the Q(x)-vector space generated by the five functions in Conjecture 2.8.1. Then

Conjecture 2.8.1 would immediately give a contradiction. This is not possible, but clearly we can get away with something weaker. As mentioned, we can prove a bound of 9 on the dimension of such functions. Now such a bound would still be sufficient as long as the span of f(x) and its derivatives were linearly independent from these five functions and gave a complementary Q(x)-vector space of dimension

- at least 5. In practice, even this fails in two respects. First, the function f(x) we construct only generates a holonomic module of dimension 4. Second, the function f(x) has additional singularities at paths in P1 ∖ {0,1,∞} to both δ = 1/9 and δ = −1/8. It turns out that we can still bound the space of functions by 9 with these additional singularities, but the numerology still falls just short of our desired application. Instead, we have to additionally also include integrations of these (and other) functions into our story, and this is how we ultimately achieve the proof of Theorem A, which is perhaps the most subtle of our applications. It seems useful, however, to give examples where the approach as described above works directly, first by reproving the (known by Lambert in 1761!) irrationality of log 3, and then (in Theorem 2.11.17) to devising a new irrationality result.


- Basic Remark 2.10.1. Turning now to the main style of applications of holonomy bounds to irrationality proofs, the following is a simple example due to Zudilin [Zud17, § 3], in which case (ii), but not case (i) of Theorem 2.7.10 provides an irrationality proof of the period log 3 out of the consideration of the integrals


x

dt √1 − 4t + t2

1 √1 − 4x + x2

f(x) :=

√3

2−

∞

xn 2n

- 1

- 2


(bn − an log 3) ·

, an ∈ Z, [1,...,n]bn ∈ Z, ∀n ∈ N.

=

n=0

(2.10.2)

For the second line, we use the binomial expansion of (1−4x+x2)−1/2 ∈ Z x/2 and the fact that −log 2 − x + √1 − 4x + x2 is an explicit primitive of 1/√1 − 4x + x2.

Of course, f(x) is not a G-function as it has transcendental coefficients from

involving√3,∞}, andlog 3;log 3rather,∈ Citgetsis acharacterizedC-linear combinationas the uniqueof two(holonomic)G-functions coefficienton P1∖{2in± such a combination to give a branch regular (holomorphic) at the smaller singularity x = 2 −

√3. (This is rather transparently revealed by the fact that both factors in (2.10.2) switch sign after a simple loop going around that singularity x = 2−

√3, and thus their product has no monodromy at x = 2 −

√3.)

But we can turn this around and get an irrationality proof of log 3 ∈/ Q as an application of Theorem 2.7.10 (and, hence, ultimately of the univalent holonomy bound). Proving log 3 ∈/ Q means precisely proving that f(2x) ∈/ Q x . Suppose not. Then f(2x) ∈ Q x has, upon clearing a fixed positive integer denominator, visibly the type (2.7.11) with r = 1 and (b1,...,br) = (1). At the same time, by construction we have f(2x) holomorphic on the domain

2 + √3 2

x ∈ Ω := C ∖

,∞

of Riemann mapping radius ρ(Ω,0) = 2(2 +

√

3) = 7.4641... &gt; 4.481689... = e3/2.

Theorem 2.7.10 (ii) proves that every such function f(2x) has to be a rational function. Obviously, the putative function from (2.10.2) (which would only have existed had log 3 been a rational number) is not rational, and so contrapositively this argument gives a proof of the irrationality of log 3.

And yet, as 2 + √3 = 3.73205... &lt; 5.43656... = 2e, the 2n[1,...,n] denominators growth rate in these approximations log 3 ≈ bn/an exceeds the reciprocal of the decay rate 2 −

√3 of the error |log 3 − bn/an| of the approximations. In other words, case (ii) applies in the theorem, whereas case (i) does not. Thus we find an irrationality proof, by G-function methods, without actually constructing any rapidly convergent explicit (holonomic) rational approximants. (A more complicated construction [Sal07, Sor16] to pass the latter requirement is known in the case of log 3, but not for say log p where p is any sufficiently big prime.)

As we will see, the usefulness of Theorem 2.5.1 lies in the possibility of using — instead of domains Ω ⊂ C as on this example — multivalent mappings such as φ(z) := λ(z), a holomorphic function on D whose derivative |φ′(0)| = 16 &gt; e2 fortuitously exceeds the growth rate of the [1,...,n]2 layer of denominators common to several linear independence problems of interest here (including the case of Theorems A and C), and which applies to the holonomic functions on P1 ∖ {0,1,∞}. △

- 2.11. The multivalent case: first new linear independence results. In this section, we prove half of Theorem 2.8.4 — namely, part (∗) — using a multivalent map φ in Theorem 2.5.1, and derive as a consequence a first Q-linear independence proof which, unlike with Basic Remark 2.10.1 to which it is otherwise entirely similar, is actually a new result. The second half of Theorem 2.8.4, which is irrelevant to this application, will be proved in § 6.8.


A key point to observe is that we shall definitely need a multivalent choice for φ.

- Basic Remark 2.11.1. Koebe’s quarter theorem states that |φ′(0)| ≤ 4 for all univalent holomorphic maps of pointed domains φ : (D,0) → (C∖{1},0), and that equality holds if and only if φ(z) = G(cz) with |c| = 1, where


2

1 − z 1 + z

4z (1 + z)2

= 1 −

G(z) :=

is Koebe’s extremal function, the Riemann uniformization map at the origin of the slit complex plane C ∖ [1,∞). In particular, if we restrict φ to univalent maps in Theorem 2.5.1 then we cannot hope to prove Theorem 2.8.4 since then

|φ′(0)| ≤ 4 &lt; 4.481689... = e3/2.

The Koebe map is 1 : 1 on the open unit disc but it extends to a 2 : 1 rational map C ∖ {±1} → C ∖ {1}. Pre-composing this quadratic rational map with the Riemann uniformization map D → C ∖ ((−∞,−1] ∪ [1,∞)), which is simply the map G(z2) = 2z/(1 + z2), we end up with the bivalent map

4

8(z + z3) (1 + z)4

1 − z 1 + z

φ : D → C ∖ {1}, φ(z) := G G(z2) =

= 1 −

.

(2.11.2) In the present section, analogously to the role of Koebe’s univalent map for the proof of Theorem 2.7.2, we make a use of the basic properties of the bivalent map (2.11.2). This map bijects (−1,1) −→≃ (−∞,1) and is bivalent on D ∖ (−1,1), taking either

of the two connected halves conformally isomorphically onto C ∖ (−∞,1]. This shows in particular that the case φ : (D,0) → (C ∖ {1},0) in Proposition 2.9.3 with Σ1 = {1,∞} and an arbitrary Σ0 ⊂ (−∞,1) can have a derivative as big as |φ′(0)| = 8. △

The continuation of this construction explains the central role of the modular lambda map in our paper:

Remark 2.11.3. We can repeat the process of getting from G(z) = 4z/(1 + z)2 to G G(z2) = 8(z + z3)/(1 + z)4 by post-composing next with the Riemann map of the complement in C of the union of the four normal external rays out from the fourth roots of unity z = ±i (the points that give additional zeros of the map (2.11.2), that we want to avoid having for Σ0 = {0}) and z = ±1 (which give values 1 and ∞ for (2.11.2), which we want to avoid having for Σ1 = {1,∞}). But the Riemann map of this Z/4-rotationally symmetrically slit region is just

G(z4). The result is the quadrivalent map

4

8√2 1 + z2 2 √1 + z4 z√2 + √1 + z4

φ : D → C ∖ {1}, φ(z) := G G G(z4) =

4 ,

(2.11.4) which has the bigger derivative φ′(0) = 8√2 while still serving in Proposition 2.9.3 for the case Σ0 = {0} and Σ1 = {1,∞}.

Continuing these iterations, we find that the nesting with n square roots

  G G ···G(z2n)

  (2.11.5)

φn : D → C ∖ {1}, φn(z) := G

continues to serve in the Σ0 = {0},Σ1 = {1,∞} case of (2.9.3), while having the derivative

−n−1

- 1

- 2+14+...+21n = 161−2


φ′n(0) = 41+

. (2.11.6)

This constructs a sequence of 2-solvable algebraic power series φ0(q),φ1(q),φ2(q),... in C q starting with the Koebe map φ0(q) = 4q/(1+q)2 and converging coefficientswise, as well as locally uniformly on q ∈ D, to the modular lambda map (1.2.8). The latter fact was known in essence to Landen, Legendre, and Gauss [BB98, § 1]

√

in the form of the arithmetic-geometric mean iteration (a,b) ⇝ a+2b,

ab . △ We base our proof of Theorem 2.8.4 on the bivalent example

φ(z) := G G(z2) = 8(z + z3)/(1 + z)4

from Basic Remark 2.11.1. Crucially, the restriction to D of this rational map has the fairly big derivative φ′(0) = 8 all the while inducing a bijection (−1,1) −→≃ (−∞,1) and conformal isomorphisms D ∩ {im(z) &gt; 0} −→≃ C ∖ (−∞,1] and D ∩ {im(z) &lt; 0} −→≃ C ∖ (−∞,1].

The rationality of this basic function also allows for an explicit formula of the double integral occurring in the holonomy bound (2.5.4). Lemma 2.11.7. The Bost–Charles double integral of the map

φ(z) := 8(z + z3)/(1 + z)4

has the following explicit evaluation:

4G π

log |φ(z) − φ(w)|µHaar(z)µHaar(w) = log 8 +

, (2.11.8)

T2

where G := L(2,χ−4) is the Catalan constant. Proof. This time, to compare with the proof of the univalent case of Theorem 2.7.1, we have the factorization φ(z) − φ(w) z − w

(1 − zw)(1 + ix − iy − xy)(1 − ix + iy − xy) (1 + z)4(1 + w)4

, (2.11.9)

= 8

which does have zeros on the unit polydisc D2: the Bost–Charles overflow [BC22, § 5] is positive, and it equals the Mahler measure

m 1 + x2 + y2 − 4xy + x2y2 = m(1 + ix − iy − xy) + m(1 − ix + iy − xy)

= 2m(1 + x + y − xy) = 4G/π,

where the two integrals make the respective unimodular change of variables (x,y) ⇝ (±ix,∓iy), and the last evaluation is due to Smyth [Boy98]. □

We will divide the proof of Theorem 2.8.4 into two parts: property (∗) in our statement of the theorem, regarding the meromorphic extendability through δ in all analytic continuations; and the derivation of the full form (2.8.5) granting (∗). We now prove the first part — property (∗) — and derive from it a showcase application

- in § 2.11.12 to Q-linear independence. The second part is subtler and will be proved in § 6.8 based on the refined holonomy bound Theorem 6.0.2.


Proof of part (∗) in Theorem 2.8.4. Suppose to the contrary that there exists a δ ∈ (−∞,1) ∖ {0} such that f(x) converges on |x| &lt; 1 while having analytic continuations along all paths in P1 ∖ {0,δ,1,∞} and with eventually a nontrivial local monodromy around x = δ. Consider the M¨obius involution x  → x/(x − 1) that fixes the origin of the expansions, preserves the [1,...,n][1,...,n/2] denominators type, exchanges the punctures 1 ↔ ∞, and maps δ ↔ δ/(δ − 1) to a different puncture (since δ ̸= 2), which is also in (−∞,1). Then the formal power series f x/(x − 1) ∈ Q x has similar properties to f(x), except now for having meromorphic continuations along all paths in P1 ∖ 0,δ/(δ − 1),1,∞ and with eventually a nontrivial local monodromy around x = δ/(δ − 1). As δ ̸= δ/(δ − 1), it follows at once that the following five functions, all of the [1,...,n][1,...,n/2] denominator type, are C(x)-linearly independent:

x x − 1

1, log(1 − x), log2(1 − x), f(x), f

. (2.11.10) We use Theorem 2.5.1 with the 5 × 2 array

t

0 1 1 1 1 0 0 12 12 12

b :=

, corresponding to the denominator types in the ordered list (2.11.10). We calculate τ(b) =

1 · 0 + 3 · 1 + (5 + 7 + 9) · (3/2) 52

69 50

= 1.38. (2.11.11) For the map φ, we select

=

8(z + z3) (1 + z)4

= 8z − 32z2 + 88z3 − 192z4 + ...,

φ(z) :=

whose basic implications we discussed in Basic Remark 2.11.1. This map meets the criteria in Proposition 2.9.3 for Σ1 := {1,∞} and Σ0 := {0,δ,δ/(δ − 1)} ⊂ (−∞,1), and with f(x) replaced by Q(x)f(x) for a suitable non-zero polynomial Q ∈ C[x]∖ {0} such that Q(x)f(x) and Q(x)f(x/(x−1)) are holomorphic (rather than merely meromorphic) under analytic continuation along the φ∗-images of all paths in D ∖ {0}. For the Q(x)-linear span H of the five functions (2.11.10), Proposition 2.9.3 thus gives φ∗H ⊂ M(D), supplying the analyticity hypotheses for Theorem 2.5.1.

By Lemma 2.11.7, the holonomy bound (2.5.4) becomes 5 = m ≤

log 8 + (4G/π) log 8 − 69/50

= 4.640395..., a contradiction. □

- 2.11.12. Some mixed periods. We give an application to irrationality of the theorem we just proved. Lemma 2.11.13. Define


- HA(x) :=

1 √1 − 4x ∈ Z x ,

- HB(x) :=

1 √1 − 4x

x

0

1 1 − t

1 √1 − 4t

dt ∈ Q x ,

- HC(x) :=

1 √1 − 4x

x

0

log(1 − t) t√1 − 4t

dt ∈ Q x ,

- HD(x) :=


x

log(1 − t) 1 − t

1 √1 − 4x

1 √1 − 4t

dt ∈ Q x .

0

Then HA(x), HB(x), HC(x), and HD(x) have |x| &lt; 1/4 for the convergence disc of their Taylor series, and continue as holomorphic functions along all paths in P1 ∖ {0,1/4,1,∞}. They have the respective denominator types 1, for HA; [1,2,...,n], for HB and [1,2,...,n][1,2,...,n/2], for HC and HD. A simple counterclockwise loop encircling the singularity x = 1/4 induces the following unipotent local monodromy operator:

- T(HA) = − HA = HA − 2HA,
- T(HB) = HB − 2L(1,χ−3)HA,
- T(HC) = HC +

π2 9

HA,

- T(HD) = HD − 2(L(1,χ−3)log 3 − L(2,χ−3))HA.


(2.11.14)

We also have

π 3√3

. (2.11.15)

L(1,χ−3) =

Proof. All are straightforward; we indicate the computation of the x = 1/4 local monodromy operator T. The first equation, T(HA) = −HA, is evident as the analytic continuation must be the unique algebraic conjugate. The equation for T(HB) follows from (2.11.15) and the closed form integration evaluation (and integration by parts using arctan(1/√3) = π/6)

HB(x) =

π 3√3

HA(x) −

arctan 1−34x √1 − 4x

2 √3

, (2.11.16)

where the second term is regular at x = 1/4. In general, just like in Basic Remark 2.10.1, for any meromorphic function f(x) around x = 1/4 we have the

meromorphy of √1−1 4x 1 x/4 √f1(−t)4t dt near x = 1/4 (with both factors switching signs under the monodromy operator T). Consequently, the x = 1/4 monodromy operator T acts by

- T(HA) = −HA = HA − 2HA,
- T(HB) = HB − 2HA

1/4

0

1 1 − t

1 √1 − 4t

dt,

- T(HC) = HC − 2HA

1/4

0

log(1 − t) t√1 − 4t

dt,

- T(HD) = HD − 2HA


1/4

log(1 − t) 1 − t

1 √1 − 4t

dt. Fairly straightforward integrations reveal the holonomic coefficients

0

1/4

1 1 − t

1 √1 − 4t

π 3√3

= L(1,χ−3), reaffirming (2.11.16), and

dt =

0

1/4

π2 18

log(1 − t) t√1 − 4t

dt = −

.

0

Lastly, an only slightly more involved integration — or a computing package leads to the evaluation of

log(1 − x) 1 − x

1 √1 − 4x

V (x) :=

dx

- as


  arctan

  arctan

  log

  

  

  

1 − 4x 3

1 − 4x 3 − i

4(1 − x) 1 + 1−34x

2i √3

−

2

 

 ,

 Li2

 

4x−1

3 − 1 4x−1

2i √3

+

3 + 1

whereupon the familiar formulas arctan

1 √3

π 6

=

,

π 3√3

,

L(1,χ−3) =

π2 12

Li2(−1) = −

,

√3 2

π2 18

Li2 e2πi/3 = −

L(2,χ−3) straightforwardly evaluate the requisite holonomic coefficient

+ i

1/4

log(1 − t) 1 − t

1 √1 − 4t

dt = V (1/4) − V (0) = L(1,χ−3)log 3 − L(2,χ−3).

0

The lemma follows from these integral evaluations. The special value (2.11.15), which we used in the preceding derivation, is none other than the Dirichlet class number formula for the complex quadratic field Q(√

−3). □

From part (∗) that we already proved in Theorem 2.8.4 (assuming Theorem 2.5.1, whose treatment is in § 7), we can thus readily derive a Q-linear independence result out of the circumstance that the x = 1/4 local monodromy operator T simultaneously transforms HA,HB,HC, and HD by a scalar multiple of the common function HA. The linear independence thus sifting through is for the holonomic coefficients in these monodromies:

## Theorem 2.11.17. The four periods

π √3

π √3

, π2, 3L(2,χ−3) −

log 3 are Q-linearly independent.

1,

In particular, the Mahler measure m

1

1

(1 + x + y)4 3

(1 + e2πis + e2πit)4 3

dsdt ∈/ Q (2.11.18)

=

log

0

0

is irrational. Proof. By Lemma 2.11.13, a C-linear combination

f(x) = aHA(x) + bHB(x) + cHC(x) + dHD(x) (2.11.19) overconverges at the singularity x = 1/4 if and only if

π2 18

π 3√3 − c

π 3√3

log 3 − L(2,χ−3) = 0.

a + b

+ d

If this relation held with some nonzero integer vector (a,b,c,d) ∈ Z4 ∖{(0,0,0,0)}, the combination (2.11.19) would have had all the requirements of Theorem 2.8.4 with δ := 1/4. Yet, clearly, f(x) does not vary holonomically on P1 ∖ {0,1,∞}, only on P1 ∖ {0,δ,1,∞} = P1 ∖ {0,1/4,1,∞}.

The irrationality of the Mahler measure (2.11.18) follows immediately by Smyth’s formula (1.1.2), which we can rewrite as

(1 + x + y)4 3

= 4m(1 + x + y) − log 3

m

3√3 π

3L(2,χ−2) − √π3 log 3 π √3

L(2,χ−3) − log 3 =

=

.

This concludes the proof assuming Theorem 2.5.1, which we already proved to imply the requisite part (∗) of Theorem 2.8.4.

Theorem 2.5.1 will be proved in § 7, and the full Theorem 2.8.4 (which we did not need in the preceding argument) will be completed in § 6.8. □

- 2.12. How we prove holonomy bounds. We distinguish three principal steps:


- (i) Setting up an auxiliary polynomials module (Q1,...,Qm), by which we

consider auxiliary functions such as F := mi=1 Qifi or its multivariable generalizations.

- (ii) Arranging a Dirichlet box principle or Thue–Siegel lemma for the unknown


coefficients of the auxiliary polynomials Qi to have the associated function F vanish to a high order at x = 0.

- (iii) Performing a Diophantine analysis of the lowest order coefficient of the auxiliary function F.


In especially favorable circumstances such as Hermite’s approximants to the exponential function [Her1874, Her1893] or the ensuing approximants to the logarithm and binomial functions [Chu79, Chu83b], step (ii) is replaced by an explicit construction of the requisite polynomials Qi. Some simplest examples are discussed

- in § 3.3. Such constructions, in the rare occasions that they are possible, usually lead to stronger quantitative results than (ii). For our intricate applications, however, as well as for the abstract theorems, some form of the Dirichlet box principle is essential.


The simplest arrangement, which already obtains some (rather poor) holonomy bound on the maximal number m of Q(x)-linearly independent functions, is the following. A commonly used corollary of Siegel’s lemma [BG06, Lemma 2.9.1] states that for a linear homogeneous system of M linear equations in which the coefficients are rational integers of absolute values bounded exponentially in a parameter α, while the number N of free variables is no less than twice the number of equations to be solved (N ≥ 2M), there exist solutions whose components are rational integers, not all zero, and with absolute values bounded exponentially in max(α,log N). (Cramer’s formula constructs explicitly a nonzero solution of the linear system as soon as the number of free variables strictly exceeds the number of equations; but the determinantal expression of this solution gives in general a bound which is exponential in Mα rather than α; in our setting with M ≍ α, this means that the Cramer solution is bounded exponentially in α2 rather than α. For Hermite–Pad´e approximants to holonomic functions this is not a methodological limitation but actually the correct size in a majority of naturally occurring cases; cf. [BC97b] for a complete study of the algebraic case.)

Following Thue [Thu77, § 11], we can improve the upper bound on the solution of the linear system, from exponential in α to asymptotically subexponential in α, by using N = (1 + C)M free variables for a large constant C. Siegel’s lemma then supplies nontrivial solutions in rational integers bounded in magnitude by exp O (α/C) ; this becomes subexponential in the asymptotic where C → ∞ after α → ∞. Hence, if we have a Q(x)-linearly independent set f1,...,fm with denominators of the type An+1[1,...,bn]σ and with m sufficiently big with regard to A,b,σ, and the smallest convergence radius of an fi(x) (this is ultimately handled in Lemma 6.2.6, in a high-dimensional setting that we will need for proving our refined bounds), Siegel’s lemma guarantees the existence of a nonzero auxiliary function

m

Qi(x)fi(x) = βxn + O(xn+1) ∈ Q x , β ∈ Q×

F(x) :=

i=1

that vanishes to some high order n at x = 0, all the while involving integer polynomials Qi ∈ Z[x] whose degrees and coefficients, taken on the logarithmic scale,10 are smaller than an arbitrary desired linear rate cn in the vanishing order n.

But the meaning of “an arbitrary desired linear rate cn” is that an arbitrarily small c &gt; 0 is attainable when the number m of independent functions fi(x) is supposed correspondingly large: giving a combined number of as many as N =

10This means that all these polynomials have degrees smaller than cn and rational integer coefficients with absolute values ≪ ecn.

mD undetermined coefficients for the auxiliary polynomial m-tuple (Q1,...,Qm) ∈ Z[x]⊕degm&lt;D. Making this quantitative will ultimately read into holonomy bounds such as (2.5.4). To explain where those derive from, observe that if the functions fi(x) are of the denominator type [1,...,b1n]···[1,...,brn], then since the auxiliary Qi(x) have integer coefficients, the lowest order coefficient β ∈ Q× is some nonzero rational number of this denominator, hence

1 [1,...,b1n]···[1,...,brn]

|β| ≥

. (2.12.1) By the prime number theorem, this gives a Diophantine lower bound by

e−(b

1+...+br)n+o(n)

on that leading coefficient. Now suppose we have a holomorphic mapping φ : (D,0) → (C,0) of derivative |φ′(0)| &gt; eb

1+...+br and turning all fi(φ(z)) ∈ C z

holomorphic (convergent) in a neighborhood of the closed unit disc z ∈ D. Then G(z) := z−nF(φ(z)) = φ′(0)nβ+O(z) is a holomorphic function in a neighborhood of the closed unit disc, but taking an exponentially large value

r

|G(0)| = |φ′(0)|n|β| ≥ exp log |φ′(0)| −

bh n + o(n) (2.12.2)

h=1

- at the center z = 0 of that disc. Yet, since by construction the degrees of the


polynomials Qi(x) are smaller than cn while their coefficients are smaller than ecn, we know in this construction that on the unit circle T the holomorphic function G(z) has the pointwise upper bound

|G| ≤ exp O c max

log |φ| · n . (2.12.3)

sup

T

T

Since we can make the coefficient c &gt; 0 arbitrarily small upon assuming m to be correspondingly big, but the maximum principle for holomorphic functions restrains the left-hand side of (2.12.2) to be not greater than the left-hand side of (2.12.3),

- our assumption of the positive rate in the lower bound (2.12.2) sets an upper limi-


tation on the maximal number m of our Q(x)-linearly independent functions fi(x). This dimension bound only depends on the holomorphic mapping φ and on the

positive difference log |φ′(0)| − rh=1 bh that occurred through (2.12.2). We call it an arithmetic holonomy bound due to the Diophantine way it was proved.

For simplicity of this sketch, we assumed the fi(φ(z)) to be holomorphic rather than meromorphic functions on a neighborhood of the closed unit disc. The general meromorphic case is handled in exactly the same way just by changing the definition of the holomorphic function G(z) to G(z) := h(z)z−nF(φ(z)), where h ∈ O(D) is a holomorphic function on a neighborhood of the closed unit disc that has h(0) = 1 and all h(z)fi(φ(z)) simultaneously holomorphic on that disc.

In particular, this sketch proves Andr´e’s holonomicity criterion (Corollary 2.6.1), for by the chain rule, the Q(x)-linear span of all f(x) in Corollary 2.6.1 is closed under the derivation d/dx. This is how holonomy arises out of finiteness theorems.

- 2.13. Refined methods. This subsection is a deeper and more technical introduction than the rest of § 2, and it serves as a more detailed summary of the ideas in the proofs of our holonomy bounds. It is not strictly required for the logic of these proofs. The reader might therefore opt to skip any part in the following, and refer back as needed later.


The rudimentary proof method we just described in § 2.12 is completely standard in the subject of Diophantine analysis. It is referred to as Gelfond’s method in the works of D`ebes [D`eb86] and Andr´e [And89, § VIII.3], and found its first applications to arithmetic algebraization in the trailblazing work [CC85b, CC85c] of David and Gregory Chudnovsky. Our Appendix B refines these ideas through the prism of Perelli and Zannier’s work [PZ84] to re-derive the bound (2.2.3) in our context, including the e ⇝ 2 coefficient reduction by a single-variable analysis. As mentioned in § 2.3, for our applications to irrationality, we have two alternative lines of holonomy bounds: one via high-dimensional techniques (Theorem 6.0.2, which implies (2.5.5)), and the other via the single variable slopes method (Theorem 7.0.1, which implies Theorem 2.5.1, and its strengthening Theorem 7.1.6). We now discuss what can be improved in the preceding scheme to obtain these two lines of refined results separately. We begin with the ideas of the proof of Theorem 6.0.2, based on Diophantine approximation in several variables. The basic idea can be summarized by saying that our multivariable evaluation module will lose none of the simplicity of the essentially one-dimensional features similar to § B, yet it also has all the added flexibility of the Law of Large Numbers inherent in any Diophantine approximation scheme with d → ∞ variables.

- 2.13.1. The possible vanishing orders. We can formulate step (i) of the preceding scheme differently. We do this just as easily in a multivariable framework with x :=


(x1,...,xd), which as we will see is ultimately advantageous for the proofs upon working with the d-th Cartesian power of the single-variable evaluation module. Given

- a Q(x)-linearly independent set {fi(x)}i∈I of Q x formal power series, to be indexed by a finite set I which for our purposes will be taken a subset I ⊂ {1,...,m}d,
- and a bounded Lebesgue-measurable subset Ω ⊂ [0,∞)d,


we can express the preceding argument by introducing a parameter D and taking (Q1,...,Qm), or (Qi)i∈I in this generality, to range from the auxiliary polynomials module

ED,I Ω := SpanZ xk : k ∈ (D · Ω) ∩ Zd ⊕I , a free Z-module of rank RD,I Ω = (1 + o(1))(#I)vol(Ω)Dd. For the original case of d = 1, I = {1,...,m}, and Ω = [0,1), we simplify the notation to ED = Z[x]⊕&lt;Dm, of rank RD,{1,...,m[0,1) } = mD.

The Q(x)-linear independence condition on the fi(x) means exactly that, for all D and Ω, the evaluation homomorphism

ψD : ED,I Ω → Q x , (Qi)i∈I  →

Qifi ∈ Q x ,

i∈I

is injective. (We drop Ω and I from the notation of ψD, as they will ultimately be considered fixed throughout the procedure, whereas D will be the first asymptotic parameter to be let → ∞.)

In the outline § 2.12, we considered some power series F(x) = βxn + O(xn+1) from the range of this evaluation map (for d = 1) that vanished at x = 0 to the exact order n. But the possible leading order exponents n ∈ Nd in any F = i Qifi ∈ ED,I Ω take up exactly RD,I Ω = dimQ(ED,I Ω⊗Q) possibilities that depend only on the evaluation module (ED,ψD), and not on the specific element (Qi) ∈ ED,I Ω. These

(vanishing) filtration jumps11 form a size-RD,I Ω subset of Nd, which we formally define in § 3.1.3.

For our final results in this paper, we ultimately only consider single variable

ODEs. The high-dimensional modules ED,I Ω arise from involving the d-fold Cartesian power

d

d

E{1,...,m}

(xs), of rank (mD)d, (2.13.2)

D,[0,1)d = ED × ··· × ED, fi(x) :=

fi

s

s=1

of the univariate module ED = ED,{1,...,m[0,1) } generated by the functions f1,...,fm ∈

- Q x of Theorem 2.5.1, and their suitable submodules — this is the idea of measure concentration in the d → ∞ limit — given by restriction to statistically preponderant subsets Ω ⊂ [0,1)d and I ⊂ {1,...,m}d.


A basic idea for our new developments here over the results in [CDT21, § 2] is a simple lemma (Corollary 3.1.11) about the commutation in the formations of Cartesian products of evaluation modules and the sets of vanishing filtration jumps. Concretely, the (mD)d filtration jumps of the evaluation module (2.13.2) are at a Cartesian power set of the form Sd for some S ⊂ N with #S = mD.

- 2.13.3. Methods from differential algebra and functional bad approximability. In our proofs of the general holonomy bounds, we use a more precise information on the vanishing filtration jumps. This takes on the role of the “zero estimates” in the traditional transcendence theory proofs. In our context, the latter can be seen as functional analogs of the Schmidt Subspace theorem on bad approximability. (See, indeed, [Wan04] for the case of algebraic functions.) Easier but cruder versions analogous rather to Liouville’s Diophantine inequality for differential algebra — include the prototypical Shidlovsky lemma [Shi89, § 3.5, Lemma 8] from the historical proof [Shi59] of the Siegel–Shidlovsky theorem on special values of E-functions, with its multitude of effectively computable variations [Chu80, § 11], [BB85, BCY04], [Ber12, § 2] available in the literature. The general bad approximability theorem was known as Kolchin’s problem ([Kol59], see Problem 3.2.7), before it was proven independently by David and Gregory Chudnovsky [CC83] and Osgood [Osg85], for


the essential case of holonomic f1,...,fm. Its statement amounts to saying that the vanishing filtration jumps set S is close to the generic jumps {0,1,...,mD−1}, in the sense that

S ⊂ 0,1,...,mD + of

1,...,fm(D) , #S = mD.

In an asymptotic sense, this almost determines the vanishing filtration jumps for all the holonomic evaluation modules of relevance to our paper: those being the modules ED,I Ω with Ω ⊂ [0,1)d of vol(Ω) = 1−od→∞(1); I ⊂ {1,...,m}d with #I = md − od→∞(md), and holonomic f1,...,fm. These improvements are discussed in § 3.2.

Technically, for the qualitative linear independence proofs of Theorem A and Theorem C (up to replacing the numerical threshold 10−6 by a smaller absolute constant), it is actually possible to avoid all recourse to this differential algebra material § 3.2. It is however an unnecessarily convoluted route to insist on; moreover, some version of the theorems collected in § 3.2 is indispensable in pursuing

11They may as well be termed the successive minima of the evaluation module, as in [Ber99] taking an inspiration from the Weierstrass gaps on algebraic curves.

any quantitative refinements to Diophantine measures of linear independence. We choose to use functional bad approximability in our main proofs as well, for the holonomy bounds in §§ 6–8, as that allows for cleaner arguments, and is actually (as far as we are aware) necessary for most of the general — qualitative! — holonomy bounds in the clean structural form in which we have stated them. We do observe, however, that such structural necessities do not concern the main |φ′(0)| &gt; eσ

case of Theorem 2.5.1 itself, which does admit clean proofs not relying on any functional bad approximability theorems. (Remark 6.0.16 shows that the |φ′(0)| &gt; eτ(b) case must make some special use of the ODE.) All this is discussed in § 7.7. The reader may compare the situation with the simpler § B, where no special information on the vanishing filtration jumps is relevant to the proof of the qualitative holonomy bound (B.0.1).

m

- 2.13.4. Multiple variables unlock the Law of Large Numbers. We next discuss how, in the d → ∞ asymptotic modeled by independent and identically distributed random variables, we can exploit the full-measure subsets Ω ⊂ [0,1)d and I ⊂ {1,...,m}d. Historically, Diophantine approximation by multiple variables was the key to refining Liouville’s bad approximability theorem |α − p/q| ≫ q−[Q(α):Q]


to Roth’s “best-possible” bad approximability measure |α − p/q| ≫ε q−2−ε (when the target α is algebraic and irrational). The purpose of the scheme12 is to make the maximum use of the free parameters count in the application of Siegel’s lemma. Having a multivariable auxiliary function F(x1,...,xd) vanish to a high (D1,...,Dd)weighted order ≥ ξd at a point (0,...,0) means to vanish all monomials xn := xn

### 1 ···xn

d with n1/D1 + ... + nd/Dd ≥ ξd. But as d → ∞ and Di → ∞ with ti := ni/Di ∈ [0,1], the Law of Large Numbers (in Chernoff’s form) for the sum di=1 ti ≈ d/2 of d → ∞ uniform and identically distributed random variables ti ∈ [0,1] shows that, with an 1 − exp(O(−dε2)) probability, ξ = 12 − ε is the correct reasonable weighted vanishing order to attain by the parameter count in the Thue–Siegel lemma. (To contrast, the single variable construction only reaches the Liouville-strength vanishing order coefficient ξ = 1/[Q(α) : Q], and the two-variables construction only reaches a vanishing order coefficient of about ξ = 1/(2 [Q(α) : Q]), giving the exponent in Siegel’s sub-Liouville theorem [Sie1921].)

- 1


d

Further work of Wirsing [Wir71, see § 4.2], aimed at correcting Roth’s Corrigendum in [Rot55] regarding approximation of an algebraic number target by algebraic number approximants of a fixed degree over Q, pivoted around a refinement of the above Law of Large numbers, the measure concentration property of

the high-dimensional hypercube [0,1]d, which states that not only d1 di=1 ti converges in probability to the expectation E[t] = 0 1 tdt = 21 as d → ∞, but further and more precisely, that with high asymptotic probability as d → ∞, the random vector (t1,...,td) ∈ [0,1]d has uniformly distributed components. This has a precise meaning in our Theorem 4.2.1 below refining [Wir71, Lemma 13]: the ε-high discrepancy set (see Definition 4.1.1)

Bεd := t ∈ [0,1)d : ∃[a,b) ⊂ [0,1), (b − a) −

1 d

#{i : ti ∈ I} ≥ ε

12Found by Siegel, and attempted with partial success by Schneider [Sch36] prior to Roth’s work [Rot55].

has d-dimensional Lebesgue measure vol(Bεd) ≤ 100exp −ε4d/300 . This is ultimately the statistical property behind the rearrangement integral in our bound

1 0 2t · (log |φ(e2πit)|)∗ dt

m ≤

(2.13.5)

log |φ′(0)| − τ(b)

discussed in § 2.4; this bound is a special case of Theorem 6.0.2 with e = 0,l = 0,φ0 = φ.

We review in § 4 the topic of measure concentration and large statistical deviations. These ideas are used not only to sift through the subsets Ω ⊂ [0,1)d and I ⊂ {1,...,m}d in the make-up of the evaluation module ED,I Ω, but also to usefully limit the shape of the monomials xn from the leading order jet of the d-variate auxiliary function F ∈ i Qifi ∈ Q x ∖ {0}. The former leads to the rearrangement integral; the latter two lead, in particular, to the refined denominators rate τ(b). We discuss in § 2.13.6 the mechanism for both these improvements. As we have mentioned in § 2.3, for the case of basic denominator types as in Theorem 2.5.1 (as well as in all the other holonomy bounds in §§ 6–7), the exact same denominator saving comes through also by the single variable method (hence no measure concentration) of § 7; while the best general denominator term comes through in Theorem 8.0.1, again by measure concentration. Although the proofs of Theorems 6.0.2 and 8.0.1 are described in different languages (one via the Thue–Siegel Lemma, the other via Bost’s slopes method), the ideas on treating denominators behind both proofs are the same, as is the scope for the further improvements in the denominators aspect.

In all three proofs of our holonomy bounds in [CDT21, § 2], we used d → ∞ for its automatic improvement of the Dirichlet exponent — namely, if M is the number of equations and N is the number of parameters, then M/N = od→∞(1), and hence the Dirichlet exponent M/(N − M) is also od→∞(1). In this paper, this aspect is shown again in (6.3.4), but for this particular point, d → ∞ is used only as a methodological feature of working with the most traditional form of the Thue– Siegel lemma. (Appendix B explains how we could bypass the auxiliary coefficients size while sticking to the single variable module ED, in a form similar to the slopes method treatment in § 7.) The input from measure concentration is by far the more essential use of the high dimensions.

The fine improvements in the numerator and denominator of the fraction (2.2.3) are however only relevant insofar that they also come with an e ⇝ 2 overall coefficient reduction. We discuss next how this is achieved by exploiting, in the Dirichlet box principle, Lemma 3.1.11 on the Cartesian power structure of the vanishing filtration jumps, in the sense described in § 2.13.1. This point will also clarify the employment of the functional bad approximability results that we mentioned in § 2.13.3.

- 2.13.6. The high-dimensional parameter count. At the outset, to have an auxiliary function F := Qifi in the range of the general evaluation module (EΩI,D,ψD)


to vanish to an order at least α at x = 0, involves solving α+dd ∼ αd/d! linear equations in the ∼ vol(Ω)(mD)d unknown coefficients of the polynomials Qi. By Stirling’s asymptotic d! = dd/ed−o(d), the maximal attainable vanishing order in the high-dimensional asymptotic d → ∞ appears to be α ∼ mdD/e. This was why in [CDT21, § 2] we have the coefficient e in the holonomy bound that we established there with the hypercube choice Ω := [0,1)d. Had we used instead the

simplex choice

Ω := {(t1,...,td) ∈ [0,1] : t1 + ... + td &lt; 1}, vol(Ω) = 1/d!, we would have entertained an asymptotic vanishing order as high as α ∼ mD (without the number e entering in as a coefficient); but in this case the functions Qi(φ(z1),...,φ(zd)) would be far too big on the unit polycircle z = (z1,...,zd) ∈ Td. In such an approach, we would have only obtained an inadequately big holonomy bound with (in the context) an exponentially larger numerator such as supT log |φ|, instead of the Nevanlinna growth characteristic T(φ) = T log+ |φ|µHaar. In the present paper, for a similar reason, we still use the hypercube shape Ω = [0,1)d, or more precisely, its measure-concentrated subsets Ω = Pϵd := [0,1)d ∖ Bϵd for the auxiliary monomials exponents range. As we discussed above, we do rely on these statistically preponderant parts of the high-dimensional hypercube in order to get the refined growth integral (2.4.2); moreover, we will explain how we use these statistics to control the shape of lowest order terms in Siegel Lemma construction in order to obtain the denominators counterpart (2.5.6) of the refined growth integral.

The Cartesian power situation is special for enforcing, as discussed in § 2.13.1, a Cartesian power structure (Corollary 3.1.11) on the vanishing filtration jumps vectors ⊂ Nd of E[0,1)d,D. These are in turn brought to exploit a certain automatic vanishing of many of the coefficients of the sought-for auxiliary function F. The simplest instance of this automatic vanishing is showcased in § B.2. Instead of directly solving for the vanishing of all the low-degree monomials of F (which we definitely need for the maximum modulus principle step when we carry out the higher-dimensional extension of step (iii) of § 2.12), we set up the Thue–Siegel lemma differently by focusing on the mD filtration jumps

0 ≤ u(1) &lt; u(2) &lt; ··· &lt; u(mD)

of the single-variable evaluation module ED. In the single-variable situation the procedure simply reduces to setting to zero the xu(p) coefficient βu(p) = 0 of F(x) for p = 1,...,mD. In general, for any subset T ⊂ [0,mD]d, we write

u(T) := (u(s1),...,u(sd)) : (s1,...,sd) ∈ T ∩ Nd&gt;0 . Then, in the measure-concentrated submodule ED,I Ω ⊂ E{1,...,mD}

d

D,[0,1)d with vol(Ω) &gt; 1 − 100exp −ϵ4d/300 , we use our (mD)d−o(d) degrees of freedom in the auxiliary polynomials coefficients to construct a nonzero F(x) = i Qi(x)fi(x) = βnxn with all auxiliary polynomials Qi having integer coefficients bounded by eϵdD in absolute value, and in which (with a sufficiently small δ ∈ (0,ϵ))

βn = 0 for all n ∈ u [0,(m − δ)D]d ∪ u (m + δ)D · Bϵd , (2.13.7) provided δ ∈ (0,ϵ) is small enough to have (m − δ)/(m + δ) &gt; exp −ϵ4/400 . For Theorem 2.5.1 when |φ′(0)| &gt; eσ

, and for some further forms of our bounds that are discussed in § 7.7 (which do cover, in particular, the ultimate application to Theorem A), it is technically possible to devise a proof directly out of this construction, and without appeal to the ideas of § 2.13.3.

m

In any event, for our practical purposes in this paper, if the reader would like to further simplify the essential mental picture, it would be very reasonable to imagine at this point that the filtration jumps are as simple as possible, namely given by u(i) = i−1. Such is for example the case with the classical Hermite–Pad´e systems that we discuss in § 3.3. The tenor of the functional bad approximability

theorems of § 3.2 is that, for the purposes of many applications including ours, such an assumption is not far from being satisfied: the Chudnovsky–Osgood theorem, as we formulated in § 2.13.3, can be stated as the upper bound u(mD) ≤ (m + ε)D + C(ε), which is at most (m + ϵ)D for D ≫ 1 if we assume ε &lt; δ &lt; ϵ. We observe as a statistical effect that the difference between u(i) and its lower bound i − 1 becomes negligible in the asymptotic analysis of D → ∞ followed by ϵ → 0. Our gateway to the functional bad approximability theorems is through Andr´e’s holonomicity criterion (Corollary 2.6.1; unless, as in the applications, the fi are a priori given holonomic), whose proof was outlined in § 2.12 and laid out in full in § B. With the Chudnovsky–Osgood theorem, the previous construction reduces simply to attaining

βn = 0 for all n ∈ [0,(m − δ)D]d ∪ (m + δ)D · Bϵd. (2.13.8)

Whichever the approach, the routine for step (iii) of 2.12 is to examine the possibilities for a lowest-order nonzero coefficient β := βn ̸= 0. On the one hand, as we discussed above, the Cartesian structure restrains n to be of the form

n = (u(p1),u(p2),...,u(pd)), for some p1,...,pd ∈ {1,...,mD}.

Since our Thue–Siegel lemma construction disposed of all the multi-indices (p1,...,pd)

in (mD + δ) · Bϵd lying in the ϵ-high discrepancy part of the hypercube, the above tuple (p1,...,pd) must belong to the complementary part (mD + δ) · Pϵd of the statistically typical points. Heuristically speaking, the components nj = u(pj) of each lowest-order exponent vector n in the Taylor series of F ∈ Q x ∖ {0} are close — as d → ∞ followed by ϵ → 0 — to some ordering of the set

{u(⌊mD/d⌋),u(⌊2mD/d⌋),...,u(⌊dmD/d⌋)}. In particular, the vanishing order in this auxiliary construction satisfies

d

ordx=0F = |n| = (1 + o(1))

j=1

d

≥ (1 + o(1))

j=1

u(⌊jmD/d⌋)

jmD/d = (1 + o(1))mdD/2,

a notable improvement of the asymptotic vanishing order parameter α ∼ mdD/e in [CDT21, § 2].

This heuristic lower estimate does indeed match the accurate asymptotic formula from using the Chudnovsky–Osgood theorem and (2.13.8). The one (fundamentally minor) technical point in arguing directly from (2.13.7), for the reader who may desire additionally here to forsake the theorems in § 3.2, is that for the discrepancy theory purposes of our proofs — the uniform distribution {p1,...,pd} ≈ {⌊mD/d⌋,⌊2mD/d⌋,...,⌊dmD/d⌋} does not preserve the ≈ relation upon applying u to both sides. This is however irrelevant to the above outline; all that matters is that the facts that u(i) ≥ i−1 and that (p1,...,pd) has asymptotically uniformly distributed components by themselves imply |n| ≥ (1+o(1))mdD/2.

- 2.13.9. Effects on denominators. We now discuss how to obtain the refined denominators saving in Theorem 6.0.2, and by extension, in Theorem 8.0.1. To illustrate the idea, we use the construction (2.13.8) contingent upon the Chudnovsky–Osgood theorem, and we consider the lexicographically minimal term β xn in F(x) among


all the terms of the minimal total degree n = |n|. Thus n ∈ (m + δ)D · Pϵd, and F is a Q[x]-linear combination of fi, where every i ∈ I is balanced, namely each i0 ∈ {1,...,m} occurs about d/m times among all ij,1 ≤ j ≤ d. The denominator of the nonzero rational number β ∈ Q× divides the lowest common multiple of the denominators of the xn terms in all formal functions from the modules Q[x]fi, as i ∈ I ranges over the balanced multi-index sets. The particular form of the denominators assumed in Theorem 2.5.1 — with the types of f1,...,fm being “from best to worst” in this order — implies that said lowest common multiple formally agrees asymptotically with the xn coefficient of fi

, where i0 is a balanced multi-index arranged in nondecreasing order. This observation yields our denominator saving term τ(b) as a “finite rearrangement integral” (2.5.6). In general, there is not a single particular i to make the asymptotic denominator of β; this “collective i0” is rather the formal effect of working only with the balanced i, which — as another effect of the measure concentration13 advantage of d → ∞ — are statistically preponderant in {1,...,m}d.

0

- 2.13.10. Complex-analytic tools. The maximum principle can be replaced by the Poisson–Jensen formula (§ 8.2.11 or [CDT21, § 2.4]) or enhanced by seeking the optimal quotient representation φ = v/u by holomorphic functions v,u ∈ O(D) with u(0) = 1 (§ B.3 and [CDT21, § 2.3]). But in the d → ∞ asymptotic we discussed in § 2.13.6, a better holomorphic dampener than u(z1)D ···u(zd)D to use in the multivariable analytic function F(φ(z1),...,φ(zd)) would be to take a suitable power of the discriminant polynomial 1≤i&lt;j≤d(zi − zj), which is very small on the part of the torus z = (z1,...,zd) ∈ Td where the set {z1,...,zd} has a non-small discrepancy from the uniform measure µHaar of the circle T. This was the ad hoc method in [CDT21, § 2.5], which fits here the most naturally into the cross-variables integration scheme stemming from § 2.13.6, ultimately leading into the bound (2.13.5). This is our treatment in § 6.5. In § 8.2.11, we give a second treatment based on the Poisson–Jensen formula.


The further refinements that we mentioned in § 2.3 are based on the following idea. If we consider another holomorphic mapping ψ : (D,0) → (C,0) also having all ψ∗fi ∈ M(D), we may replace a subset of the φ(zj) in F(φ(z1),...,φ(zd)) by ψ(zj), and carry out a similar analysis thus using the combined analytic maps φ and ψ. To use φ for j ∈ S1 and ψ for j ∈ S2, for some partitioning {1,...,d} = S1⊔S2 of the indexing set into proportionally large subsets S1 and S2, observe that upon taking our holomorphic dampener to be a suitable power of

(zi − zj)

(zi − zj),

1≤i&lt;j≤d,i,j∈S1

1≤i&lt;j≤d,i,j∈S2

the main contribution to the growth of the auxiliary function pullback on Td comes from the part of the torus z ∈ Td where both sequences (zj)j∈S

have a small discrepancy from the uniform distribution on the circle T. The point is that, when we estimate the leading-order xn coefficient β by the analytic method, only the variables indexed by j ∈ S1 use φ while the variables indexed by j ∈ S2 use ψ. We select the partition so as to minimize the upper bound from maximum principle over z ∈ Td. For a given φ, we may certainly take our second (or, repeating the procedure, our “next”) map to be ψ(z) := φ(rz) for an arbitrary 0 &lt; r &lt; 1. As far

### and (zj)j∈S

1

2

13Here basically amounting to the maximality of the central multinomial coefficients, cf. Lemma 6.2.4.

as φ is not univalent, we prove that depending on the size of nj, one may choose for the variable zj a certain optimal radius r = r(nj) ∈ (0,1) to obtain a strictly better estimate. This is the idea behind the improvement from the bound (2.13.5) to the full Theorem 6.0.2.

- 2.13.11. A dynamic box principle or a finer Geometry of Numbers. The basic sketch given in § 2.12 was grounded in a “static” Thue–Siegel lemma construction: find-

ing a nonzero auxiliary function F ∈ ED, then arguing “by extrapolation” from putting together the arithmetic and the analytic properties of the lowest-order nonzero coefficient β ∈ Q×. This simple-minded procedure is insufficient for obtaining the original holonomy bound (2.1.1) by a single-variable analysis, because in the Thue–Siegel lemma of § 2.12 it is impossible to attain a small Dirichlet exponent M/(N −M) &lt; c all the while having a near-maximal vanishing order M ≈ N. In [CDT21, § 2] we exploited the decaying Dirichlet exponent under d → ∞ (in the present paper, this is the step (6.3.4)), making the issue go away in the highdimensional analysis. As the Bost–Charles work [BC22] made it abundantly clear, it is possible to prove (2.2.3), even with the coefficient reduction e ⇝ 2, by onedimensional methods once the rudimentary Thue–Siegel lemma is replaced by a sufficiently precise arrangement of the pigeonhole or Minkowski arguments. Our Appendix § B gives an essentially elementary such proof based on the dynamic box principle technique of Perelli and Zannier [PZ84, Lemma 1]. This may be also read

- as an introduction to Bost’s slopes method framework, whose idea is very similar but cast into the language of Hermitian vector bundles over SpecZ, and which is the content of § 7. △

We now discuss the more specific ideas for the proofs of Theorems 7.0.1, 7.1.6, and 7.1.13 via Bost’s method of slopes. Common ingredients (with the simplification applied to a single variable situation) are §§ 2.13.3 and 2.13.10.

2.13.12. Bost’s slopes method with ingredients from Bost–Charles [BC22]. We adapt the notation from § 2.13.1 to consider a filtered Z-module ED and an evaluation homomorphism ψD. (In the bulk of § 7, we opt to rather work with x1−DED as that allows for a more natural identification with the global sections of a certain ample line bundle; for simplicity here, we stick to the positive degree monomials, like we do in one of our more elementary slopes method variations in § 7.5.) We let ED(n) ⊂ ED to denote the nth vanishing order filtration, namely the submodule consisting of those elements whose image under ψD vanishes to order at least n

- at x = 0. The evaluation homomorphism ψD : ED → Q x then induces a set




of monomorphisms ψD(n) on the graded quotients. Once one endows ED with a Euclidean lattice structure, one can define an arithmetic degree of the underlying

Hermitian vector bundle ED, and the heights of the evaluation maps ψD(n). (Doing this involves fixing a lattice of Q x and endowing it with a pro-Euclidean struc-

ture. This then defines the local and global heights of ψD(n) following [Bos20, § 1.4.3]. We stick to the natural lattice choice, namely Z x with pro-Euclidean structure

induced from using {xn}Nn=0−1 for an orthonormal basis of each finite-dimensional quotient R x xNR x of R x .)

Bost’s slopes inequality (7.2.14) provides an upper bound on the arithmetic

degree of ED in terms of the heights of the evaluation maps ψD(n). In [Bos01, Bos04], Bost proved various algebraicity criteria in arithmetic-geometric settings

similar to § 2.1. His methods combined a crude version of the global arithmetic Hilbert–Samuel formula, used as a lower bound on the arithmetic degree of ED, with local complex and p-adic analysis tools, employed to devise place-by-place upper bounds on all the local heights of all the evaluation maps ψD(n). The algebraization results then sift out from the slopes inequality under the D → ∞ asymptotic. The recent work of Bost and Charles [BC22] is written (in part) under the framework of Bost’s theory [Bos20] of theta invariants of infinite-dimensional Hermitian vector bundles over arithmetic curves, but one can certainly interpret the arguments in the language of the more rudimentary slopes method. We stick to the latter choice because the convexity enhancements in § 7.1 seem to be more of an analytic than a geometric nature, and we do not attempt here to include these into the theory of the theta invariant.

The main ingredients of the proofs of the bounds (2.2.4) and (2.2.5) are the arithmetic Hilbert–Samuel formula for the exact asymptotic arithmetic degree of ED, and a choice of the Euclidean structure giving rise to ED based upon optimizing the complex analysis of the archimedean local heights of ψD(n). The latter relies on the standard tools of the subject: the Poincar´e–Lelong and Poisson–Jensen formulas. One technical point in Bost and Charles’s theory [BC22, § 4], needed for carrying out the arithmetic intersection number computations, is to extend the scope of the classical Arakelov theory to allow for Green functions and Hermitian metrics that are not necessarily smooth but have, in Bost and Charles’s terminology, a Cb∆ regularity: a condition [BC22, Def. 4.1.1] related to using continuous Green functions locally of bounded variation. We use this framework in §§ 7, 8.

- 2.13.13. Varia. To prove Theorem 7.0.1, we use the same Euclidean norm on ED⊗Z


- R as alluded to in the final paragraph of § 2.13.12; and we adapt the same complex


analytic estimates on the archimedean local heights of ψD(n). On the other hand, based on the denominator type (7.0.1), we choose a new Z-sublattice of ED ⊗Z Q to optimize the comparison between the arithmetic degree of ED and the combined non-archimedean heights of all the evaluation maps ψD(n) involved in the slopes inequality (7.2.14). The latter brings out the vanishing filtration jumps sets § 2.13.1 of the evaluation module, and this is where the theorems from § 3.2 (as summarized by § 2.13.3) are used in this method also.

The extra input for Theorem 7.1.6 rests on the idea of § 2.13.10 with the multiple holomorphic maps φ,ψ,... for devising sharper estimates on the vari-

- ous archimedean local evaluation heights h∞(ψD(n)) in accordance with the range of n/D. We stick to the choice ψ(z) = φ(rz) derived from a single holomorphic ambience φ : D → C, where the convexity property in log r for various Nevanlinnastyle growth characteristic functions implies that, in the multivalent case, there is always some improvement from every single intermediate radius r ∈ (0,1]. Ultimately this leads to the limiting form in Theorem 7.1.10, where the total convexity saving is presented as a dr/r integral over r ∈ [0,1] of the square of an analog of the Ahlfors–Shimizu covering area function. Such a principle applies to a number of variations of the Nevanlinna characteristic of a meromorphic map that could be used for the principal term of the holonomy bounds, including the traditional Ahlfors–Shimizu characteristic figuring in [BC22, Prop. 5.4.5]; more significantly for us (see Ex. 8.1.16 for an illustrative comparison), it holds for the Bost–Charles


characteristic that we define in § 7.1.2 (sticking for simplicity to the most basic case that we use of a holomorphic mapping D → C).

We remark on the other hand that once we involve this new improvement on the archimedean local evaluation height bounds from using a finite set of intermediate radii r, Bost and Charles’s choice of Euclidean norm on ED ⊗Z R is no longer the optimal in general (unless φ is univalent). We propose in Theorem 7.6.4 a heuristically optimal choice (see Remark 7.6.7) for the Euclidean norm. △

3. Filtered evaluation modules and Functional Transcendence

In this section, we develop the structure of the vanishing filtration jumps of the multivariable evaluation modules of auxiliary polynomial functions that we described in § 2.13.1. Their formalism and the basic facts are collected in § 3.1, where we prove the commutativity in the formation of Cartesian products and vanishing filtration jump exponent vectors of the evaluation modules. In § 3.2, we survey some of the literature on the classical Shidlovsky lemma from the historical proof [Shi59] of the Siegel–Shidlovsky theorem on special values of E-functions, and the deeper work of Chudnovsky and Osgood on the functional Schmidt subspace theorem — Kolchin’s problem — in differential algebra. This finer information simplifies the statements and proofs of our arithmetic holonomy bounds, and it is furthermore indispensable for any refinements to quantitative linear independence measures and Diophantine inequalities. We do nevertheless remark that, following indications in § 7.7, one could in principle dispense with the differential algebra theorems for the particular qualitative linear independence proofs in this paper. Finally, just to give a sense of completeness and a proper historical context, we collect in § 3.3 some of the most basic examples of perfect Pad´e approximants to holonomic functions, which can be considered as a prototype and an introduction to the functional bad approximability theorems collected in § 3.2.

- 3.1. The evaluation module for Cartesian products. We formalize the discussion of § 2.13.1.


3.1.1. Evaluation module. Consider a bounded Lebesgue-measurable subset Ω ⊂ [0,∞)d and a finite indexing set I. In practice we will think of I as a subset of {1,...,m}d, and so we will use the boldface notation for the index elements i ∈ I. We fix for the time being an I-tuple of Q(x)-linearly independent formal power series

fi(x) ∈ Q x , x := (x1,...,xd), i ∈ I. The finite-rank free Z-modules in the following will all depend on the given function fi, which will be considered as fixed and dropped from the notation.

Definition 3.1.2. The evaluation module (ED,I Ω,ψD) defined by the data

((fi)i∈I;D;Ω)

is a pair of a finite-rank free Z-module ED,I Ω together with a Z-module homomorphism ψD : ED,I Ω → Q x , constructed as follows. For ED,I Ω, take the Z-linear span of all I-tuples of monomials xk(i) with k(i) ∈ (D · Ω) ∩ Zd for all i ∈ I. For ψD, we take the Taylor series development map Z-linearly generated on the basis by the Taylor expansion of xk(i)fi(x):

ψD : ED,I Ω ⊗Z Q → Q x , xk(i)  → xk(i)fi(x) ∈ Q x .

The evaluation map ψD is an injective homomorphism, precisely by the Q(x)linear independence we assumed on the I-tuple fi(x) ∈ Q x .

3.1.3. Evaluation filtration. Consider the filtration of the infinite-dimensional Qvector space Q x of formal power series in d commuting variables x := (x1,...,xd), obtained by firstly grading the monomial basis xn by the total degree |n| := n1 + ... + nd, and then filtering the n+d−d−11 -dimensional Q-vector space homogeneous piece of degree-n elements by the lexicographical ordering of the exponents n = (n1,...,nd) with |n| = n:

m ≺ n ⇐⇒ either |m| &lt; |n|, or |m| = |n| and m precedes n lexicographically.

We denote the successor function of this total ordering by n  → n+. The resulting filtration on

F(n)

Q x =: F =

n∈Nd, ≺

+) ∼= Q are one-dimensional with basis the class of the unique monomial xn in F(n) ∖ F(n

is split and maximal: the successor quotient Q-vector spaces F(n)/F(n

+). Using the monomorphism ψD : ED,I Ω → F, the (Nd,≺)-filtration on F induces an (Nd,≺)-filtration on the Q-vector space ED,I Ω ⊗Z Q:

ED,I,(Ωn) := ψD−1 F(n) ⊂ ED,I Ω ⊗Z Q.

The monomorphism ψD : ED,I Ω → F induces a monomorphism on the graded successive quotients:

+)

+). and since the codomain of this monomorphism is the one-dimensional Q-vector space F(n)/F(n

ψD(n) : ED,I,(Ωn)/EI,(n

D,Ω → F(n)/F(n

+), it follows that ∀n ∈ Nd, dimQ ED,I,(Ωn)/EI,(n

+)

D,Ω ∈ {0,1}. (3.1.4)

The sum of all those {0,1} dimensions equals dimQ(ED,I Ω ⊗ Q) = rank(ED,I Ω). It follows that the vanishing filtration jumps set

+)

VD,I Ω := n ∈ Nd : dimQ ED,I,(Ωn)/EI,(n

D,Ω = 1 ⊂ Nd satisfies

+)

#VD,I Ω = rank(ED,I Ω), and EI,(n

D,Ω = ED,I,(Ωn) for n ∈/ VD,I Ω. (3.1.5)

The ≺ filtration also shows that n ∈ VD,I Ω are exactly the exponents that occur in the monomials xn in the leading order jet |n| = ordx=0(F) of some nonzero element F ∈ ψD ED,I Ω) ∖ {0}.

We have proved:

Lemma 3.1.6. Under the total ordering (Nd,≺) and the above premise of the Q(x)-linear independence of the power series (fi)i∈I, there are precisely rank(ED,I Ω) exponent vectors n ∈ Nd for which there exists a nonzero element G ∈ ψD ED,I Ω) ⊂

Q x whose ≺-minimal exponent monomial is cxn for some nonzero c ∈ Q×.

Furthermore, for any G ∈ ψD ED,I Ω) ∖ {0} of x = 0 vanishing order n, and for any nonzero monomial cxn in G of the minimal degree |n| = n, there exists an F ∈ ψD ED,I Ω) with ≺-minimal monomial xn.

- 3.1.7. Cartesian products. Consider two bounded Lebesgue-measurable subsets Ω1 ⊂


[0,∞)d

### and Ω2 ⊂ [0,∞)d

, a positive integer D ∈ N&gt;0, two respective index sets I1 and I2 as above, and for each h ∈ {1,2}, two respective Ih-tuples of Q x(1h),...,x(dh)

1

2

-linearly independent formal power series {fi}i∈I1

,{gj}j∈I2

. These respective data sets define two evaluation modules ψD(h) : EI

h

D,Ωh → Q x(h) , as well as a (d1 + d2)-variable evaluation module EI

h

1×I2

D,Ω1×Ω2, the Cartesian product, defined by the Q(x(1),x(2))-linearly independent (I1 × I2)-tuple of formal power series fi(x)gj(y). There is hence a tautological Z-module isomorphism

−→≃ EI

1×I2

EI

### D,Ω1 × EI

D,Ω1×Ω2, (fi(x),gj(y))i∈I

2

1

D,Ω2

(3.1.8)

1,j∈I2  → (fi(x)gj(y))(i,j)∈I

1×I2 ,

1×I2

under which the evaluation map ψD : EI

D,Ω1×Ω2 → Q x(1),x(2) of the product commutes with the product of the evaluation maps

(ψD(1),ψD(2)) : EI

### D,Ω1 × EI

D,Ω2 → Q x(1),x(2) .

1

2

In combination with Lemma 3.1.6, this remarks leads to the following key result, which we can most succinctly express by saying that the formation of Cartesian products of evaluation modules commutes with the formation of their vanishing filtration jumps.

Lemma 3.1.9. Fix the Q(x(1))-linearly independent I1-tuple fi(x(1)) i∈I

### and the Q(x(2))-linearly independent I2-tuple gj(x(2)) j∈I

1

. Under the notation and premises of the current § 3.1, the vanishing filtration jumps of the associated evaluation modules satisfy

2

1×I2

### D,Ω1 × VI

D,Ω1×Ω2 = VI

VI

D,Ω2, (3.1.10) 1+d2 = Nd

2

1

- as subsets of Nd


### × Nd

. In view of the importance of this basic lemma for the sequel, we give two proofs.

1

2

First proof of Lemma 3.1.9. By (3.1.5) and (3.1.8), the two sets in the asserted equality (3.1.10) are finite and of the same cardinality

2×I2

rank(EI

D,Ω1×Ω2) = rank(EI

### D,Ω1)rank(EI

D,Ω2). It therefore suffices to prove that one of these sets is contained by the other. But VI

1

2

1×I2 D,Ω1×Ω2

### D,Ω1 × VI

D,Ω2 ⊆ VI

1

2

is made clear by the following product construction. For any pair n1 ∈ VI

D,Ω1 ⊂ Nd

1

1

### and n2 ∈ VI

D,Ω2 ⊂ Nd

### , there exist by definition two auxiliary function evaluations G1(x(1)) ∈ ψD EI

2

2

### D,Ω1 ⊂ Q x(1) and G2(x(2)) ∈ ψD EI

### D,Ω2 ⊂ Q x(2) such that n1 is the ≺-minimal exponent in G1(x(1)) = c1·(x(1))n

1

2

### +... among the totally ordered exponent set (Nd

1

### ,≺), and n2 is the ≺-minimal exponent in G2(x(2)) = c2 · (x(2))n

1

### + ... among the totally ordered exponent set (Nd

,≺). Consider then the product

2

2

G(x(1),x(2)) := G1(x(1))G2(x(2)) ∈ Q x(1),x(2) . By construction of the Cartesian product, we see that G belongs to the evaluation range ψD EI

2×I2

D,Ω1×Ω2 . It has the nonzero coefficient c1c2 ∈ Q× in the multidegree

### (n1,n2) ∈ Nd

1+d2,≺) total ordering of the exponents, this is the minimal multidegree in G. It is certainly of the minimal possible vanishing order |n1|+|n2|, for by definition of ≺ the factor power series G1 and G2 have respective vanishing orders |n1| and |n2|. Now the monomial degrees (u,v) in G having the minimal possible order |u| + |v| = |n1| + |n2| have, by |u| ≥ |n1| and |v| ≥ |n2|, partial degrees |u| = |n1| and |v| = |n2|. We have n1 ⪯ u and n2 ⪯ v. By the definition of the lexicographical ordering, if (u,v) ̸= (n1,n2), it follows that (n1,n2) ≺ (u,v). Hence, through the example of G(x(1),x(2)) = c1c2 · (x(1))n

### × Nd

= Nd

1+d2. We claim that for the (Nd

1

2

1×I2

+ ..., we have found that (n1,n2) ∈ VI

(x(2))n

D,Ω1×Ω2, and in this way we have proved the requisite inclusion VI

1

2

D,Ω1×Ω2. □ Second proof of Lemma 3.1.9. We can also directly see the reverse inclusion,

1×I2

### D,Ω1 × VI

D,Ω2 ⊆ VI

1

2

1×I2

VI

D,Ω1×Ω2 ⊆ VI

### D,Ω1 × VI

D,Ω2. Let

1

2

1×I2 D,Ω1×Ω2

Qi,j(x(1),x(2))fi(x(1))gj(x(2)) ∈ ψD EI

F(x(1),x(2)) =

i∈I1, j∈I2

be an arbitrary auxiliary function evaluation of the Cartesian product module, with (Nd

1+d2,≺) minimal monomial β · (x(1))n

(x(2))n

. Then

1

2

∂|n

2|

1 n2!

### F(x(1),x(2)) = β · (x(1))n

+ ... ≺-higher terms ,

1

(∂x(2))n2 x(2)=0

for the monomials of this specialization are exactly the γ · (x(1))k such that γ · (x(1))k(x(2))n

### are monomials from F(x(1),x(2)). In this way, n1 ∈ VI

### D,Ω1. Similarly, n2 ∈ VI

1

2

1×I2

D,Ω2, and the requisite inclusion VI

D,Ω1×Ω2 ⊆ VI

### D,Ω1 × VI

D,Ω2 is proved. □

2

1

2

We record the main corollary we will use.

Corollary 3.1.11. Consider a positive integer D ∈ N&gt;0 and an m-tuple f1,...,fm in C x of C(x)-linearly independent formal power series. For these data, there exists a sequence

0 ≤ u(1) &lt; ··· &lt; u(mD) of mD non-negative integers such that the following holds for every d = 1,2,3,...:

In every nonzero formal power series of the shape F(x) :=

(xd) ∈ C x1,...,xd ∖ {0},

### (x1)···fi

Qi(x)fi

1

d

i∈{1,...,m}d

where Qi(x1,...,xd) ∈ C[x1,...,xd] are polynomials having all their partial degrees degx

Qi &lt; D, all monomials βxn with minimal total degree |n| = n1 + ... + nd have

j

n ∈ 0 ≤ u(1) &lt; ··· &lt; u(mD) d ⊂ Nd.

Proof. Take the evaluation module ψD : ED,{1,...,m[0,1) } → Q x defined by the Q(x)linearly independent power series f1,...,f∈Q x . Clearly, rank ED,{1,...,m[0,1) } = mD. We define

0 ≤ u(1) &lt; ··· &lt; u(mD) = VD,{1,...,m[0,1) } ⊂ N

to be the vanishing filtration jumps for this single-variable evaluation module. By

- Lemma 3.1.9, it then follows for each d = 1,2,3,... that the Cartesian d-th power


d

evaluation module E{1,...,m}

### D,[0,1)d ,ψD defined by the Q(x1,...,xd)-linearly independent formal power series fi(ξ) := fi

### (x1)···fi

(xd) has vanishing filtration jumps

1

d

- at exactly the d-th Cartesian power set


d

D,[0,1)d = 0 ≤ u(1) &lt; ··· &lt; u(mD) d ⊂ Nd. The result now follows by Lemma 3.1.6. □

V{1,...,m}

- 3.2. Functional bad approximability. When the functions f1,...,fm ∈ Q x are holonomic, it turns out possible to almost completely determine the mD vanish-


ing filtration jumps of the ensuing univariate evaluation module ED := ED,{1,...,m[0,1) }. This is the content of the Chudnovsky–Osgood theorem 3.2.13, which can be seen as a functional analog for holonomic functions of the Roth–Schmidt bad approximability theorem. The roots of all of this are in Hermite’s memoir (discussion in § 3.3 below) on the exponential function and the transcendence of the number e.

Basic Remark 3.2.1. For the system {f1,...,fm} = {eα

mx} of pairwise distinct exponential functions, Hermite [Her1893], in a letter published in 1893 (after having published similar formulas already in [Her1874]), found the explicit C[x]-linear combination of the maximal x = 0 vanishing order for an arbitrary degree vector (D1,...,Dm) ∈ Nm:

1x,...,eα

m

exz µHaar(z) (z − α1)D1+1 ···(z − αm)Dm+1 =:

Pi(x)eα

ix, R &gt; max

|αi|,

i

|z|=R

i=1

1 (D1 + ... + Dm + m)!

m

m

x−1+

i=1(Di+1) + O x

i=1(Di+1) ,

=

(3.2.2) This follows upon unfolding the residue calculus of the complex contour integral and finding the thus-explicitable polynomials P1,...,Pm to have the exact degrees deg Pi = Di. The right-hand side of (3.2.2) follows by Di partial integrations upon computing the integrand residues at the poles z = α1,...,αm in the bounded component of C ∖ {|z| = R}; on the other hand, the x = 0 exact vanishing order development (3.2.2) follows by computing the residue at the unique pole z = ∞ in the complementary component. Having for these particular polynomials — the so-called type I Hermite–Pad´e approximants — the exact degrees deg Pi = Di (which can furthermore be taken completely arbitrary), and this exact vanishing order (3.2.2), proves by an argument similar to the proof of Lemma 3.1.6 that for arbitrary polynomials Q1,...,Qm ∈ C[x], the strongest possible form of (rational) functional bad approximability is in place:

ordx=0 (Q1f1 + ... + Qmfm) ≤

m

(deg Qi + 1) − 1. (3.2.3)

i=1

Mahler [Mah68] termed such systems perfect, and found a few other examples (incidentally obtainable from Hermite’s formula by a substitution and a limit [Chu83b, page 331]), including the binomial system

{(1 − x)α

### ,...,(1 − x)α

1

m

### }, when all αi − αj ∈/ Z, (3.2.4)

and, under the additional constraint14 D1 ≤ D2 ≤ ··· ≤ Dm, the logarithm system [Mah19b, Jag64]

{1,log(1 − x),log2(1 − x),...,logm−1(1 − x)}. (3.2.5)

In [Mah53], Mahler used the explicit linear forms for the system (3.2.5) to prove the explicit inequality |π − p/q| &gt; q−42 for all positive integers p,q ≥ 2. Gregory Chudnovsky [Chu79, Chu83b, Chu83a] has used (like Thue, Siegel, and Baker before him, cf. § 3.3.3) the systems (3.2.4) and (3.2.5) to derive excellent effective irrationality exponents for suitable roots

n

b/a from rational numbers, as well as for logarithms of rational numbers. A fairly general class of perfect systems are the Angelesco–Nikishin systems [Ang1919, Nik80, Sor96, NS91] in the theory of the Cauchy transform and orthogonal polynomials; their perfection was proven in full generality by Fidalgo Prieto and L´opez-Lagomasino [FPLL11a, FPLL11b]. The fact that the Pad´e approximants to the polylogarithm system {f1,...,fm} = {1,Li1,Li2,...,Lim−1} turn out to be Angelesco–Nikishin systems was at the root15 of Ball and Rivoal’s work [Riv00, BR01] on the arithmetic of zeta values.

In the particular case D1 = ··· = Dm = D − 1, we can equivalently express the functional bad approximability property (3.2.3) into the framework of § 3.1: it precisely means that the evaluation module ED has the vanishing filtration jumps set

VD,{1,...,m[0,1) } = {0,1,...,mD − 1}. (3.2.6) △

In differential algebra, as we briefly indicated in § 2.13.3, Kolchin [Kol59] proved an analog of Liouville’s Diophantine inequality, and asked16 for an analog of the fundamental theorem on algebraic numbers that Roth had proved four years prior:

Problem 3.2.7 (Kolchin’s Problem). Given a non-rational formal power series solution f ∈ C x ∖ C(x) of some linear ODE L(f) = 0 over C(x), to prove that (2+ε)max(deg P,deg Q)+Oε,f(1) is the highest x = 0 vanishing order possible for the error f(x) − P(x)/Q(x) in any rational function approximation.

In fact, Kolchin’s setup was more general and not limited to linear ODEs; he worked in an arbitrary nontrivial valued differential field, and his Liouville inequality [Kol59, § 5] thus also applied to arbitrary (nonlinear) ODEs over C(x). The first such result, weaker than Kolchin’s, appears to be Maillet’s [Mai1906, page 266].

In terms of our evaluation modules in § 3.1, Kolchin’s Liouville-type result for the case of a formal power series solution to an rth order linear ODE L(f) = 0 can be expressed by saying that the 2D vanishing filtration jumps in the module defined by {f1,f2} = {1,f} are contained by {0,1,...,rD + OL(1)}. His (implicit) Roth-type conjecture is that they should in fact be contained by {0,1,...,(2 + ε)D + Oε,L(1)} for every ε &gt; 0.

Independently in the same year, Shidlovsky [Shi59] (see also [Shi89, § 3.5, Lemma 8], [Lan66, § VII.3], or [Mah76, § 4]) discovered a more accurate form of the functional

14Sometimes termed weak perfection. 15As a starting or inspiration point, even though they ultimately devised a different (but

related) function system, see [FR03, Th´eore`me 1] or [Fis04, § 2.4].

16From [Kol59]: “It remains to make the obvious remark, in view of the deep Thue–Siegel– Roth improvement of Liouville’s theorem (see K. F. Roth, Mathematika vol. 2 (1955) pp. 1–20), that it would be desirable to obtain a similar improvement in the present theorem.”

Liouville inequality in the case of linear ODEs over C(x), and used it to complete the main results of Siegel’s algebraic independence theory [Zan14, Sie49] for special values of E-functions. We reformulate Shidlovsky’s lemma into our language of the vanishing filtration jumps.

Theorem 3.2.8 (Shidlovsky). For the case of a system {f1,...,fm} whose Q(x)linear span is m-dimensional and closed under the derivation d/dx, there exists a constant C = C(f1,...,fm) such that, for every D ∈ N&gt;0, the vanishing filtration jumps of the evaluation module ED,{1,...,m[0,1) } satisfy

VD,{1,...,m[0,1) } ⊆ {0,1,...,mD + C}, #VD,{1,...,m[0,1) } = mD. (3.2.9)

Although Shidlovsky’s original work did not supply an effective procedure to compute the constant C out of the rank-m first-order linear differential system y′ = Ay that has y = (f1,...,fm)t as a solution, such theorems were eventually obtained, firstly by Chudnovsky [Chu80, Corollary 11.3.10] in the Fuchsian case (which is certainly the case we are concerned with, see Remark 3.2.12 below), and then eventually in the general case by Bertrand, Beukers, Chirskii, and Yebbou, see [BB85] as complemented by [BCY04, § 3]. A far-reaching generalization of Shidlovsky’s lemma is in Bertrand [Ber12, Th´eor`eme 2].

We state only a crude version of Chudnovsky’s result on the Fuchsian case. A brief treatment of this explicit zero estimate is also sketched in Andr´e’s book [And04, § III, Appendix].

Theorem 3.2.10 (Chudnovsky). Suppose the system f := {f1,...,fm} ∈ Q x m∖ (xQ x )m of Q(x)-linearly independent formal power series arises as the full component vector of some solution y = ft to a Fuchsian first-order linear differential system y′ = Ay, where A ∈ Mm×m (Q(x)). Let S ⊂ P1 be the set of poles in the matrix of rational functions A, and define h := s∈S εs, where εs is the negative of the smallest real part of any exponent that occurs in the asymptotic development of any one of the functions fi(x) at the regular singular point x = s of the Fuchsian ODE.

Then, for all D ∈ N&gt;0, the mD vanishing filtration jumps of the evaluation module ED,{1,...,m[0,1) } are contained by the set

VD,{1,...,m[0,1) } ⊆ 0,1,2,...,mD + (#S − 2)

m 2

+ mh ; #VD,{1,...,m[0,1) } = mD. (3.2.11)

Remark 3.2.12. Thanks to the work on the global nilpotence property by David and Gregory Chudnovsky [CC85a], [DGS94, § VIII], [And89, § VI], [DV01] and the theorem of Honda and Katz [DGS94, § III.6], [And89, § IV.5.3], the holonomic power series in all our (abstract) theorems in this paper are automatically of the Fuchsian class: they have only regular singular points (with rational exponents). Hence Theorem 3.2.10 applies to them as an explicit Shidlovsky bound. For the proofs of Theorem 2.5.1 and all its generalizations, this theorem is already sufficient under the supplemental assumption — which is satisfied in all the applications we could conceive of — that the Q(x)-linear span of f1,...,fm is closed under the derivation d/dx. This remark could also have a significance for the project of refining our qualitative linear independence results to quantitative measures of linear independence.

At the same time, the proof of the Chudnovskys’s theorem (namely: of Galoˇckin’s canceling factorials property and the global nilpotence of an integrable connection that admits at least one G-series formal solution with C(x)-linearly independent components) itself relies on a suitable qualitative Shidlovsky lemma [DGS94, Prop. VIII.2.3], [CC85a, Theorem 3.1, Lemma 8.3], [And89, § VI.2] in the dual form for simultaneous — that is now type II Hermite–Pade´ — functional rational approximants fi ≈ Pi/Q, 1 ≤ i ≤ m, selected to have integer coefficients of controlled size as provided by the Thue–Siegel lemma. △

All these theorems also embed as very special cases into the broader subject of zero multiplicity estimates for functions satisfying a possibly nonlinear algebraic differential system. This path was opened up by the groundbreaking works of Nesterenko [Nes88] and Brownawell–Masser [BM80]. We refer to Binyamini [Bin16] for a survey, a modern treatment, and refinements of a large portion of the literature on this rather vast topic; and to [Nes96, NP01] for applications to algebraic independence. In the special context of linear ODEs, the separate streams opened up by Kolchin and Shidlovsky converged in the early 1980s with the resolution of Problem 3.2.7, independently by David and Gregory Chudnovsky [CC83] and Osgood [Osg85].

Theorem 3.2.13 (Chudnovsky, Osgood). Consider an arbitrary set {f1,...,fm} of holonomic functions in Q x . That is, our only assumption now is that each of the formal power series fi(x) separately satisfies some nonzero linear ODE Li(fi) = 0. For an arbitrary ε &gt; 0, there exists a constant C(ε) = C(ε;L1,...,Lm), effectively computable from the arguments in [CC83, § 2], such that for all D ∈ N&gt;0, the vanishing filtration jumps of the evaluation module ED = ED,{1,...,m[0,1) } satisfy

VD,{1,...,m[0,1) } ⊆ 0,1,2,...,(m + ε)D + C(ε) , #VD,{1,...,m[0,1) } = mD.

In conjunction with Corollary 3.1.11, these theorems can be summarized into the following proposition.

- Lemma 3.2.14. Let f1,...,fm ∈ C x be C(x)-linearly independent holonomic power series: there exist nonzero linear differential operators Li over Q(x) with Li(fi) = 0. Then, for every ε &gt; 0, there exists a constant C(ε) ∈ R, in principle effectively computable from the datum (ε;L1,...,Lm) alone, such that the following is true.


We consider an arbitrary positive integer d ∈ N&gt;0, and write

d

(xs) for i := (i1,...,id) ∈ {1,...,m}d.

x := (x1,...,xd), fi(x) :=

fi

s

s=1

Consider further an arbitrary positive integer D ∈ N&gt;0 and, over i ∈ {1,...,m}d, an arbitrary set of polynomials

Qi &lt; D for all j ∈ {1,...,d} and i ∈ {1,...,m}d. Then, in the nonzero formal power series

Qi(x) ∈ C[x1,...,xd] with degx

j

Qi(x)fi(x) ∈ C x1,...,xd ∖ {0},

F(x) :=

i∈{1,...,m}d

every lowest-order nonzero monomial term β xn in F(x) has necessarily an exponent vector n = (n1,...,nd), all of whose components satisfy

nj ≤ (m + ε)D + C(ε).

If moreover the Q(x)-linear span of f1,...,fm is closed under the derivation d/dx, then ε = 0 could be taken.

- Remark 3.2.15. David and Gregory Chudnovsky conjecture [CC83, page 5161] that ε = 0 could be taken in Theorem 3.2.13, and therefore — as a consequence


— also in Lemma 3.2.14. However, this conjecture remains unproved even for the case [Wan04] of algebraic functions. △

At this point, for the logic of the proofs, the reader may skip directly ahead to § 4. The remainder of § 3 collects some examples, placed in their historical context, behind the theorems that we borrowed without proof in § 3.2.

- 3.3. Some explicit constructions of Hermite–Pad´e approximants. For the rest of § 3, we collect a few simplest and most fundamental illustrating examples, aiming at a modest attempt at sketching the historical seeds of some of the basic ideas in the proofs of the theorems on functional bad approximability that we collected in § 3.2, but also of the broader concept of holonomy bounds and the way we use them in our present paper. A quintessential illustrating example for the key point in the proofs of Shidlovsky type theorems on functional bad approximability can be taken as the explicit (in the simple case outlined here) determinantal identity (3.3.6) from the theory of the hypergeometric ODE. The number-theoretic relevance of such identities was found by Thue when he created the subject of non-effective Diophantine approximation. Our approach here to Ap´ery limits has perhaps some faint similarity to Thue’s paradigm with its organic ineffectivity; the proofs that we have of the explicit holonomy bounds of


- Theorem 2.5.1 do not17 contain, even in principle, any effective procedure for the far more elusive problem of outputting a set of Q(x)-vector space genera-


tors for the finite-dimensional holonomic module H(b1,...,br;φ) attached to a given holomorphic mapping φ : (D,0) → (C,0) paired up to a given denomi-

nators type ri=1[1,...,bin] subject to |φ′(0)| &gt; eb

1+...+br. Yet, when favored by the presence of suitable anchors (such as we have in § 10) and levers (such as we have in § 9, § 12.1 and § 14.2), the Diophantine repellency principles can occasionally be turned around into true Diophantine inequalities and linear independence proofs. With Thue’s method, it took over seventy years until a fairly general-scope theory, on a scale comparable to the Gelfond–Baker method of linear forms in logarithms, started to emerge at the hands of Bombieri and his coauthors [Bom82, BM83, Bom93, BC97a].

But we should probably begin this discussion by delving a bit into our subject’s proper origin: the work of Hermite by which he proved the transcendence of e.

17Except in the case b = 0 of integer coefficients. In that very special case, even a much more precise integral finiteness counterpart is contained in the work of Bost and Charles [BC22, § 9.1], in an implicitly effective form.

- 3.3.1. Hermite approximations. The memoir [Her1874] on the exponential function was based on the explicit Hermite–Pad´e approximants to the functions 1, ex, e2x,..., erx in order to prove the transcendence of e by specializing x := 1. For


- r = 1 the formula is


1F1 −m −m − n

;x − ex · 1F1 −n −m − n

;−x

ex 0 1 e−txtm(t − 1)n dt (m + n)!

xm+n+1

= −

m!n! (m + n)!(m + n + 1)!

= (−1)n−1

xm+n+1 + O(xm+n+2)

(3.3.2)

for the unique (up to scalar multiple) combination B(x) − exA(x) with deg A ≤ n,deg B ≤ m that vanishes at x = 0 to order at least m + n + 1. As we can see from the explicit formula, the vanishing order is in fact exactly equal to m + n + 1. The existence of such a regular array of formulas further proves that for any pair A(x),B(x) of nonzero polynomials of degrees n = deg A and m = deg B, the combination B(x)−exA(x) has x = 0 vanishing order at most m+n+1, with equality if and only if the form B(x) − exA(x) is a scalar multiple of (3.3.2). This means that the holonomic function ex is very badly approximable by rational functions. Hermite’s philosophy, which was later taken up by Siegel who started his 1929 paper [Zan14] in exactly the same way as Hermite [Her1874] — outlining an analogy between numbers, to be approximated in the archimedean absolute value, and functions, to be expanded in power series and approximated in terms of the x = 0 vanishing order, — was that the functional formulas could be specialized at algebraic arguments to yield a full set of small linear forms with integer coefficients in the numbers (the special values) of interest; which in turn can often be used to prove the Q-linear independence of those numbers. The bad approximability property serves as the sieve for expressing and recognizing a full (linearly independent) set of linear forms, both in the holonomic functions and in their special values, once these are constructed to be reasonably small: as in the functional formula (3.3.2) and its specializations at the algebraic arguments. In Hermite’s method, the functional bad approximability of ex (suitably generalized to include all the powers 1,ex,e2x,...,erx), via identities such as (3.3.2), can be specialized at x := α ∈ Q× to derive the Hermite–Lindemann–Weierstrass theorem on the transcendence, and furthermore the bad approximability, of the special value eα.

The content of Shidlovsky’s lemma 3.2.8 and the Chudnovsky–Osgood theorem 3.2.13 can approximately be described as the statement that a property (only very slightly relaxed) of bad approximability by rational functions is in place for any set of holonomic functions. We illustrate this on the most classical cases of perfect systems.

3.3.3. The Hermite–Pad´e approximants to (1 − x)ν. We have the hypergeometric polynomials identity of Jacobi [Jac1859, § 8] to describe explicitly the Pad´e table for the binomial function (cf. [Zan14, page 75], or Siegel’s introductory paper for

Thue’s Selected Works volume [Thu77, § 2]): 2F1 −ν − n − m −m − n

ν − m − n −m − n

;x − (1 − x)ν · 2F1

;x

m+ν m+n+1

2F1 −ν + n + 1 m + 1 m + n + 2

= (−1)n

;x xm+n+1

(3.3.4)

- m+n
- n


m+ν m+n+1

= (−1)n

xm+n+1 + O(xm+n+2),

- m+n
- n


proved for instance by verifying that all three terms satisfy the second-order Gauss hypergeometric equation with parameters α = −ν − n,β = −m,γ = −m − n, and are therefore C-linearly dependent (the argument is also in [Sie37, Hilfssatz 1]). In this identity, the hypergeometric series on the left-hand side (3.3.4) terminate to polynomials of degrees m and n, and so they give precisely the [m/n] Hermite–Pad´e approximant Bm,n(x) − (1 − x)νAm,n(x) to the binomial function (1 − x)ν, for any ν ∈ C∖Z. As the xm+n+1 coefficient in the formula (3.3.4) is nonzero, we see here another explicit example of a bad approximability by rational functions.

Now with ν ∈ Q, a standard game of Diophantine approximation, both in ineffective (the original and simplest proof of Thue’s theorem for the special case of r-th roots from rational numbers) and, in favorable rare circumstances, effective works (Thue, Siegel, Baker, and Gregory Chudnovsky [Chu83b]), is to take the diagonal [n/n] of the Pad´e table, specialize x to some rational number ξ ∈ (0,1) ∩ Q, and exploit the ensuing small linear forms whose generating function

∞

Bn,n(ξ) − (1 − ξ)νAn,n(ξ) zn

n=0

∞

2F1 −ν − n − n −2n

ν − n − n −2n

;ξ − (1 − ξ)ν2F1

;ξ zn

=

(3.3.5)

n=0

∞

∞

zn (den(ν)den(ξ))2n 2nn

zn (den(ν)den(ξ))2n 2nn

Z + (1 − ξ)ν

∈

Z

n=0

n=0

√1−ξ 2

−2

is holonomic on C ∖ 1±

and overconvergent at the smaller of these singularities 1+

√1−ξ 2

√1−ξ 2

−2

−2

; so the convergence disc of (3.3.5) is |z| &lt; 1−

, the distance to the next singularity. Baker [Bak64] famously used the {2,3,∞}-adic properties of (3.3.5) with the choice ν := −1/3 and ξ := 3/128 — so (1 − ξ)ν = (8/5)√3 2, and the 3-adic convergence radius is 1/√3, thanks to |ξ|3 = |3/128|3 = 1/3, rather than the “generic” 1/3√3, — to derive the explicit sub-Liouville inequality | 3

√2 − p/q| &gt; 10−6q−2.995. (Baker’s analysis is synthesized by [Chu83b,

- Theorem 3.5], following which Chudnovsky sets forth to compute the exact de-


nominators asymptotic to refine the crude 4n from 2nn , and thus improve Baker’s effective irrationality measure to 2.43; see also [Chu79].)

r

a/b, this analysis stands no chance for a sub-Liouville effective irrationality measure (unless b is much bigger than a). But Thue [Thu77, § 9], in his groundbreaking paper Bemerkungen u¨ber gewisse N¨aherungsbru¨che algebraischer Zahlen written in 1907, proved the ineffective irrationality measure 1+r/2+ϵ by — in effect — observing that one excellent rational

For the general cubic (or higher) root

a/b ∈ Q× ∩ (0,1) yields the infinite set of fair rational approximants

### approximant p/q ≈

r

pBn,n (1 − aqr/bpr) qAn,n (1 − aqr/bpr) ≈

- a

- b


r

,

and that these form a fairly dense net of fair approximants, thus precluding — by the gap principle — the existence of a second excellent p′/q′ ≈

r

a/b. For that Thue used the x := 1−aqr/bpr specialization in the polynomial identity (cf. [Sie37, Hilfssatz 2], or [AR80, Lemma 2] for an axiomatization)

(n!)2 (2n)!(2n + 1)!

An,n(x)Bn+1,n+1(x) − An+1,n+1(x)Bn,n(x) = (−1)n−1

x2n+1, (3.3.6)

with the nonvanishing determinant proving at once the requisite non-equality pBn+1,n+1 (1 − aqr/bpr) qAn+1,n+1 (1 − aqr/bpr) ̸=

pBn,n (1 − aqr/bpr) qAn,n (1 − aqr/bpr)

, for all n = 0,1,2,....

For arbitrary algebraic targets α ∈ Q (other than r-th roots or cubic irrationalities), where Thue could not rely on the explicit Hermite–Pad´e approximants to the binomial functions (1 − x)ν, he instead employed [Thu77, § 11] the Dirichlet box principle, in a flash of insight in the 1908 paper Om en generel i store hele tal uløsbar ligning, to derive the existence of similar (but vaguer) polynomial identities. His key discovery was that the inexplicit polynomial identities found nonconstructively by the Dirichlet box principle worked, grosso modo, in essentially the same way as in the explicit special case of (3.3.4) and (3.3.6). In particular, Thue used a Wronskian determinant to replace the explicit determinant (3.3.6), now evaluating to some nonzero degree-2n+1 polynomial of the form x(2−η)nV (x), with small coefficients, for a suitably small parameter η &gt; 0. As deg V ≤ ηn+1 — or alternatively, as Thue argued, since the coefficients of V are small, — the polynomial V (x) has forcibly a low order of vanishing at the point x = 1−aqr/bpr. Then Thue runs the construction after taking the corresponding derivative of his auxiliary polynomials. (See also Zannier [Zan09, § 2] or Masser [Mas16, § 12] for a detailed treatment and a discussion of nuances.)

Shidlovsky’s lemma is a different generalization of Thue’s Wronskian argument, whose proofs can still roughly be summarized by a (higher rank) determinantal identity akin to (3.3.6) (of which the latter is strictly speaking a particular and representative case) remaining “almost in the monomial form.” It includes Theorems 3.2.8 and 3.2.10, and their multiple variations such as [Bom81, § 3] from the proof of Bombieri’s G-functions theorem that we discuss in § 15.1, and [DGS94, Prop. VIII.2.3], [CC85a, Theorem 3.1, Lemma 8.3] from the proof of the Chudnovskys’s fundamental theorem that we mentioned in Remark 3.2.12.

3.3.7. The Hermite–Pad´e approximants to log(1 − x). We have [Jac1859, § 8] (see also Feldman–Nesterenko [PS98, ch. 2, § 3.2], Jager [Jag64], and Chu [Chu05] for various generalizations)

n

n

2

2

n k

n k

(Hn−k − Hk)(1 − x)k + log(1 − x)

(1 − x)k

2

k=0

k=0

(3.3.8)

1

tn(t − 1)n (tx − 1)n+1

x2n+1 (2n + 1) 2nn

= x2n+1

+ O(x2n+2),

dt = −

0

where Hr := rk=1 1/k are the harmonic numbers.

- Remark 3.3.9. In terms of the general Meijer G function


m j=1 Γ(bj − s) nj=1 Γ(1 − aj + s)

ds 2πi

Gm,np,q ab1 ··· ap

zs

1 ··· bq z =

,

q j=m+1 Γ(1 − bj + s) pj=n+1 Γ(aj − s)

ℜ(s)=σ

the remainder term in (3.3.8) can be expressed also as −(n!)2 G22,,02 n+10 n+10 1 − x . This general definition as a Barnes integral is valid under the assumption that all

poles of all Γ(bj − s) are on the right of the integration line ℜ(s) = σ, while all poles of all Γ(1 − aj + s) are on the left of that line. △

Here,

n

k=0

n k

2

(1 − x)k = 2F1 −n − n 1

;1 − x = xnPn

- 1

- 2n n!


Pn(x) :=

d dx

n

(x2 − 1)n

2 − x x

,

(3.3.10)

in terms of the Legendre polynomials Pn(x): the complete orthogonal system on [−1,1] under the Lebesgue measure and the normalization Pn(1) = 1. Their generating series

∞

1 √1 − 2xz + z2

Pn(x)zn (3.3.11)

=

n=0

is precisely the function whose integrality properties — namely: that Pn is integervalued on the odd integers, amounting to the Z[x] polynomials (2x)nPn(1/x) in § 3.3.13 below — we exploit in § 14.

If like in § 3.3.3 we multiply (3.3.8) by zn and sum the generating series over n ∈ N, the resulting

Q[x] z + log(1 − x)Z[x] z

function is holonomic in z and has its Z[x] z and Q[x] z components satisfy the homogeneous and inhomogeneous first-order ODEs

(−1 + 4z − 2xz − x2z2)Y ′(z) + (2 − x − x2z)Y (z) = 0 and (−1 + 4z − 2xz − x2z2)Y ′(z) + (2 − x − x2z)Y (z) = −x,

respectively. These are holonomic functions on

√1 − x x

2

1 ±

C ∖ {p−(x),p+(x)}, p±(x) :=

,

(3.3.12)

where these singularities can be also directly obtained from (3.3.10) and (3.3.11). Specializing x = 1/n and y = 1/m, we have

p−(1/n)p+(1/m)/|mn| = 1 + o|m/n|→1(1).

This asymptotic is related to the analyticity mechanism with Hadamard products in § 14.1, and could be also used there as an alternative, but ultimately equivalent given § 3.3.13 just below, proof of Theorem C.

- 3.3.13. The Hermite–Pad´e approximants to log 11+−xx . The change of variables x  → 2x/(1 + x) in (3.3.8) rewrites the formula thus:


n

2

1 − x 1 + x

n k

(Hn−k − Hk)(1 − x)k(1 + x)n−k + log

(2x)nPn(1/x)

2

k=0

1

tn(t − 1)n (2tx − 1 − x)n+1

x2n+1 (2n + 1) 2nn

+ O(x2n+2).

= (x + x2)2n+1

dt = −

0

In § 14 we use the generating functions of these formulas specialized to x := 1/a with a a large odd integer.

4. Concentration of measure

If we randomly and independently sample a very large number n−1 of uniformly distributed points of the segment [0,1], the n spacings that remain will be almost surely close to some ordering of the set {log(n/j)/n : 1 ≤ j ≤ n}, while the n − 1 sample points themselves will be almost surely close to some ordering of the set {j/n : 1 ≤ j &lt; n}. These facts are simplest expressions of the Law of Large Numbers in statistics, with the precise quantitative decay rates being captured by the concentration of measure phenomenon of Dvoretzky and Milman [MS86, Mil92, Led01] for the high-dimensional ℓr-ball, in the respective cases r = 1 and r = ∞. A popular expression of the measure concentration principle, due to Gromov [Gro07, § 321.20], is to say that the observable diameter of the unit volume ℓr-ball in the asymptotic of high dimension n is on the order of only √1n = o(1), in contrast to its diameter as a metric space which is on the order of √n. It is the observable and not the metric properties that are relevant to the various auxiliary polynomial constructions undertaken in Diophantine approximation.

These specific distributions (and the finer statistics) are best expressed by the fact [BGMN05, Theorem 1] (going back18 to Emile´ Borel [Bor1914, § V] for the

- r = 2 case of the Euclidean ball; see also [SZ90, Lemma 1] or [RR91, § 3]) that the normalized volume measure of the n-dimensional ℓr ball is generated stochastically by the random vector


X1 (|X1|r + ... + |Xn|r + Z)1/r

Xn (|X1|r + ... + |Xn|r + Z)1/r

,...,

,

where X1,...,Xn are independent and identically distributed random variables with probability density function 2Γ(1+11 /r)e−|t|

r

, and Z is a jointly independent random variable with the exponential density function e−t · χ[0,∞)(t). Moreover, the concentration function is Gaussian. These features are general, while for our purposes here, only the simplest statement with the ℓ∞-ball is used. In this r → ∞ limiting case, one additional (but only technical) simplification is that the random vector components in the stochastic generation of µ[−1,1]n are independent rather than merely asymptotically independent.

In the multivariable auxiliary Diophantine constructions §§ 6 and 8, we will use measure concentration ideas as described in § 2.13.4. One aspect of this is

18The classic theorem relating the normal distribution to the Euclidean sphere is popularly ascribed to Poincar´e in 1912, but see [DF87, § 6] for a scrupulous historical research, and a discussion of a broader context.

to constrict the component sets {kj} of the high-dimensional exponent vectors k in all the monomials xk occurring in the auxiliary polynomial constructions from the evaluation modules that we introduced in § 2.13.1 and studied in § 3.1. This type of application is among the most standard in Diophantine approximation, after the classic works of Roth [BG06, § 6.3.5] and Schmidt19 [BG06, § 7.5.15], and especially Wirsing [Wir71, § 4.2] (see also [Sto74, Theorem 7.2.1] for two alternative and more detailed treatments of the relevant material from Wirsing’s argument). Methodologically our high-dimensional Diophantine analysis in § 6 is rather similar to the multivariable auxiliary polynomial constructions that Wirsing used in the proof of his theorem on the bad approximability of a fixed algebraic target by algebraic approximants of a given degree.

- 4.1. The Erd¨os–Tura´n bound. Recall the definition of the box discrepancy function on the hypercube; cf [CDT21, § 2.5.3].


Definition 4.1.1. The (normalized, box) discrepancy function D : [0,1]n → (0,1] is the supremum over all closed intervals I = [a,b] ⊂ [0,1] of the defect between the length µLebesgue(I) = b − a of I and the proportion of points falling inside I:

1 n

#{i : ti ∈ I} .

µLebesgue(I) −

D(t1,...,tn) := sup

I⊂[0,1)

With the identification [0,1)n −→≃ Tn induced from e(t) := exp(2πit), harmonic analysis on the circle supplies a basic way to upper-bound the discrepancy function. The Erd¨os–Tur´an inequality states [DT97, Theorem 1.14]

K

e(kt1) + ... + e(ktn)

1 K + 1

1 k

n ∀K ∈ N, (4.1.2) in terms of the character sums on the group T.

D(t1,...,tn) ≤ 3

+

k=1

- 4.2. The large deviations bound. The following estimate will be critical.


- Theorem 4.2.1. There exist two absolute constants C,c ∈ R such that for any ε &gt; 0 and any n ∈ N, the set


Bεn := {t ∈ [0,1]n : D(t) ≥ ε} has n-dimensional Lebesgue measure smaller than Ce−cε

4n.

For instance, the proof will show that we can take c = 1/300 and C = 100 in this theorem.

19In the proof of Schmidt’s Subspace theorem, the “d + 1” exponent for the bad approximability in projective space Pd receives a probabilistic explanation as the reciprocal of the equal expectations of the individual coordinates of a point ξ taken at random from the surface boundary of the d+1-dimensional standard simplex. The concentration property, used for the parameter count at the auxiliary polynomial construction in the Thue–Siegel lemma, states precisely that all the column sums in a tall n × (d + 1) matrix made of n → ∞ such independent and identically distributed random rows ξ converge in probability to the expectation n/(d + 1), at an asymptotic rate exponential in −n. See [FW94, § 3, Example 1] for a broader context of Harder–Narasimhan filtrations on graded algebras of auxiliary functions. The work of Faltings and Wu¨stholz made a deeper use of probability measures which, in combination with the Faltings product theorem for directly treating the nonvanishing of the auxiliary construction at the special point, ultimately eliminates the difficult geometry of numbers part from Schmidt’s proof.

Remark 4.2.2. The existence of an exponential (in the negative of the dimension) asymptotic decay rate is a hallmark of basic concepts of entropy in the theory of large deviations [Ell06]. The specific rate estimate worked out in Theorem 4.2.1 is of no consequence for our purposes, but its existence is used crucially in §§ 6, 8. An alternative path to Theorem 4.2.1, not using harmonic analysis and the Erd¨os–Tur´an bound (and with different, indeed better numerical constants c,C), but instead taking for base the rudimentary Chebyshev estimate [Wir71, Lemma 12], can be derived from the bound ≤ e−πr

2

on the concentration function [Led01, Prop. 2.8] for the uniform measure on [0,1]n. In Ledoux’s book, the latter concentration inequality is obtained as a consequence [Led01, Cor. 2.6] under a contraction of the sharp estimate ≤ e−r

2/2 for the concentration function of the canonical Gaussian measure on Rn. The latter, in turn, is traditionally a consequence of L´evy’s isoperimetric inequality on the Euclidean sphere [Led01, Theorem 2.3]. △

Our proof of Theorem 4.2.1 will be based on the most standard form of Hoeffding’s concentration inequality [Hoe63]. For the sum of independent random variables X1,...,Xn taking values in the interval [−1,1], Hoeffding’s inequality [BLM13, Theorem 2.8] bounds the large deviation tail probability exponentially by

2n/2. (4.2.3)

P X1 + ... + Xn − E[X1 + ... + Xn] ≥ εn ≤ 2e−ε

On changing ε to ε/2 and using the triangle inequality and the subadditivity of probability, we can apply this to the real and imaginary parts of T-valued independent random variables Z1,...,Zn to get the following variant:

- Lemma 4.2.4 (Hoeffding). The sum of independent random variables Z1,...,Zn taking values in the complex unit circle T has the tail probability large deviations bound


2n/8. (4.2.5)

P Z1 + ... + Zn − E[Z1 + ... + Zn] ≥ εn ≤ 4e−ε

Proof of Theorem 4.2.1. In combination with the Erd¨os–Tur´an bound, we derive a proof of the theorem, with the following explicit estimate. Take Z1,...,Zn to be independent and uniformly distributed points of the circle T. Then E[Z1k + ... + Znk] = 0 for all k = 1,2,..., giving uniformly by Hoeffding’s bound (4.2.5)

Z1k + ... + Znk n ≥ ε ≤ 4e−ε

1 k

2k2n/8. (4.2.6) It follows that for every K ∈ N and ε &gt; 0 the probability

P

K

Z1k + ... + Znk n ≥

3 K + 1

1 k

3 K + 1

2n/8.

+ 3Kε ≤ 4Ke−ε

P

+ 3

k=1

If we firstly change ε to (ε/6)2 and then select K := ⌊6/ε⌋, we derive

K

Z1k + ... + Znk n ≥ ε ≤ min 1,(24/ε)e−ε

3 K + 1

1 k

4n/288 .

inf

P

+ 3

K∈N

k=1

(4.2.7) By the Erd¨os–Tur´an inequality (4.1.2), the left-hand side of (4.2.7) is an upper bound on our requisite vol(Bεn) = vol({D(t) ≥ ε}). The right-hand side of (4.2.7) is majorized by 100e−ε

4n/300 for all n ≥ 1 and all ε &gt; 0. □

5. The cost of an integration

The basic idea of our solution [CDT21] of the unbounded denominators conjecture is that we can get useful holonomy bounds on certain Q(x)-linear spaces of algebraic functions that come from a supposed Z q modular function f(τ) on a noncongruence subgroup of SL2(Z), expanded formally in the modular function x = λ/16 via the equality of rings Z q = Z x . In that setting, the key point was in getting an asymptotically tight holonomy bound which only runs into a contradiction upon successively including more and more functions with the transformation f(τ) ⇝ f(pτ) for a range of primes p, and finding that the increase in the dimension of Z q modular functions is more than the increase in the holonomy bound, unless f(τ) was congruence to begin with.

In our present paper, we have a somewhat analogous scheme where the role of the transformation f(τ) ⇝ f(pτ) is taken up by an integration f(x) ⇝ (f(x) − f(0))dxx . Here it is more of a gamble whether or not the increase in the dimension (which we compute in § 12 and § 14.3 for our main application to Theorems A and C) turns out enough of a compensation for the increase in the bound (which comes entirely through the added denominators, and is handled in the present section by a prime number theorem estimate). We find it astonishing that the integrations gamble succeeds as a crucial ingredient for both of our main applications in the present paper: Theorem A on the Q-linear independence of 1,ζ(2), and L(2,χ−3), and Theorem C on the irrationality of certain products of two logarithms.

This section establishes some preparatory Lemmas which will be used to compute the added denominator cost for including such integrations into the setup of Theorem 2.5.1. The upshot will be the integration cost function of Definition 6.0.1 of the next section, and our main result Theorem 6.0.2 where this function is used to define an added denominators term τ♯ to the τ(b) of Theorem 2.5.1.

The following lemma is a direct consequence of the prime number theorem.

## Lemma 5.0.1.

- (1) If k ∼ γn for a fixed γ ∈ (0,1], the lowest common multiple Ln,k of the consecutive integers n − k,n − k + 1,...,n is asymptotic under n → ∞ to

exp

 

 

⌊1/γ⌋−1

h=1

1 h

 k +

n ⌊1/γ⌋

+ o(n)

 .

This bound is uniform for all γ ≥ γ0, where γ0 &gt; 0 is a fixed constant, in the following sense, for any ϵ &gt; 0, there exists N = N(γ0,ϵ) such that for all n ≥ N and γ ≥ γ0, the error term is at most ϵn.

- (2) If k = o(n), then the lowest common multiple Ln,k of the consecutive integers n−k,n−k +1,...,n is exp(o(n)). Moreover, as n → ∞, we have for all 0 ≤ k ≤ n,


 k +

 ,

 

 

⌊1/γ⌋−1

n ⌊1/γ⌋

1 h

Ln,k ≤ exp

+ o(n)

h=1

where γ = k/n and and if k = 0,γ = 0, the above formula is to be interpreted as exp(o(n)). The error term o(n) in this upper bound is uniform.

- Basic Remark 5.0.2. If k ≥ n/2, then [1,2,...,n] = [(n − k),...,n], because if p ≤ n then some multiple of p lies in [n/2,n]. Hence Ln,k does not depend on k


within this range. With γ = k/n and n → ∞, the exponent in this inequality in terms of γ as a multiple of n is given in Figure 5.0.3. △

Figure 5.0.3. The bound for log(Ln,k)/n as a function of γ = k/n with n → ∞.

Proof of Lemma 5.0.1. We begin with part (1). By the prime number theorem, the main term in [1,...,n] (after taking log) is given by p≤n log p (i.e., we may just count primes without counting multiplicities). The error term here is independent of γ. Thus the exponential asymptotic rate of [n − k,...,n] is given by counting how many of the primes p ≤ n divide at least one among n − k,...,n. The only primes p ≤ n not occurring in this count are those that admit an a ∈ N&gt;0 such that ap &lt; n−k and (a+1)p &gt; n. Given such an a, the primes p in question are exactly the primes from the interval (n/(a + 1),(n − k)/a). This is a non-empty interval if and only if a + 1 &lt; 1/γ; in which case its length equals n((1 − γ)/a − 1/(a + 1)). Hence, log [n − k,...,n] amounts to

 1 −

  + o(n)

⌊1/γ⌋−1

((1 − γ)/a − 1/(a + 1))

n

a=1

 γ

 

  + 1/(⌊1/γ⌋)

  + o(n).

⌊1/γ⌋−1

= n

1/a

a=1

Note that from our assumption γ ≥ γ0, the above sum is a finite sum with a uniform upper bound on its number of terms. Also, the error term from the prime number theorem is uniformly controlled as it is only being applied to intervals whose lengths and endpoints are controlled uniformly in n.

We now consider case (2) of Lemma 5.0.1. The precise formulation of the first assertion is that for any ϵ &gt; 0, there exist N = N(ϵ) and δ = δ(ϵ) such that for all n &gt; N and all k &lt; δn, we have Ln,k &lt; ϵn. This is a consequence of (1). More precisely, for δ &lt; 1/2 by definition, for all k &lt; δn, we have

 

 

 δn +

 

⌊1/δ⌋−1

1 h

n ⌊1/δ⌋

Ln,k ≤ Ln,δn = exp

+ oδ(n)

.

h=1

≤ exp δ(1 + log(1/δ)) + (1/δ − 1)−1 n + oδ(n)

Note that limδ→0 δ(1 + log(1/δ)) + (1/δ − 1)−1 = 0; we pick a δ = δ(ϵ) with δ(1 + log(1/δ)) + (1/δ − 1)−1 &lt; ϵ/2. For this δ, by (1), there exists N = N(δ,ϵ) = N(ϵ) such that for n &gt; N, the error term oδ(n) &lt; (ϵ/2)n. Then for all n &gt; N and k &lt; δn, we have Ln,k &lt; ϵn.

The precise formulation of the second assertion is that for any ϵ &gt; 0, there exists N = N(ϵ) such that for all n &gt; N and all 0 ≤ k ≤ n, we have

 k +

 

⌊1/γ⌋−1

n ⌊1/γ⌋

1 h

log Ln,k ≤

+ ϵn.

h=1

Note that from the proof of the first assertion above, there exists δ = δ(ϵ) such that the above inequality holds for all n &gt; N1(ϵ) and k &lt; δn. Moreover, from part (1) with γ0 = δ, the above inequality holds for all n &gt; N2(δ,ϵ) = N2(ϵ). Thus the desired bound holds for all n &gt; max{N1(ϵ),N2(ϵ)}. □

The following is a variant of the above lemma. Lemma 5.0.4.

- (1) Fix γ0 ≤ γ0′ ∈ (0,1). For k,l ≤ n such that γ0 ≤ k/n and γ0 ≤ l/n ≤ γ0′,

the logarithm of the product L≥n,kl of the primes p &gt; l that have some multiple in the interval [n − k,n] is asymptotic — as n → ∞ uniformly with respect to k,l — to

 k

⌊(n−k)/ max(k,l)⌋

h=1

1/h

  +

n ⌊(n + (l − k)+)/max(k,l)⌋

− l

+

+ o(n),

where α+ := max(0,α) and the convention being that bh=a is over all integers in the range a ≤ h ≤ b, and the empty sum is zero.

- (2) Moreover, as n → ∞, for all 0 ≤ k,l ≤ n, we have


 k

  +

⌊(n−k)/ max(k,l)⌋

+

n ⌊(n + (l − k)+)/max(k,l)⌋

log L≥n,kl ≤

− l

1/h

+ o(n),

h=1

where the error term is uniform with respect to all k,l.

(If k = l = 0, the right-hand side of the above bound is to be interpreted as o(n).)

Proof. We begin with part (1). As in the proof of Lemma 5.0.1, the primes p ≤ n that do not have any multiples among n − k,...,n are the ones that lie in

∪a⌊n/k=1 ⌋−1 (n/(a + 1),(n − k)/a). The new assumption here that p &gt; l implies that a &lt; (n − k)/l, and hence that

∪a⌊(=1n−k)/k⌋(n/(a + 1),(n − k)/a) ∩ (l,n]

0−1

= ∪h

a=1 (n/(a + 1),(n − k)/a) ∪ (max(n/(h0 + 1),l),(n − k)/h0), where h0 = ⌊(n − k)/max(k,l)⌋.

By the prime number theorem, our asymptotic is given by

= k

h0

((n − k)/a − n/(a + 1)) − (max(n/(h0 + 1),l) − n/(h0 + 1)) + o(n)

n − l −

a=1

h0

h0

1/a + (n/(h0 + 1) − l)+ + o(n)

1/a + max(n/(h0 + 1),l) − l + o(n) = k

a=1

a=1

n ⌊(n − k)/max(k,l)⌋ + 1

n ⌊(n + (l − k)+)/max(k,l)⌋

and n/(h0 + 1) =

=

.

The precise formulation of the second assertion (2) is that for any ϵ &gt; 0, there exists N = N(ϵ) such that for all n &gt; N and all 0 ≤ k,l ≤ n, we have

 k

  +

⌊(n−k)/ max(k,l)⌋

+

n ⌊(n + (l − k)+)/max(k,l)⌋

log L≥n,kl ≤

− l

1/h

+ ϵn.

h=1

By Lemma 5.0.1 (2), there exists δ = δ(ϵ) such that for all n &gt; N1(ϵ) and all k ≤ δn, we have

log L≥n,kl ≤ log Ln,k &lt; ϵn. Therefore, we now assume k &gt; δn. For l &lt; min{δ,ϵ/2}n &lt; k, by Lemma 5.0.1(1), we have that for n &gt; N2(δ,ϵ/2) = N2(ϵ),

 k

  +

⌊(n−k)/k⌋

n ⌊n/k⌋

log L≥n,kl ≤ log Ln,k ≤

+ (ϵ/2)n

1/h

h=1

 k

  +

⌊(n−k)/k⌋

+

n ⌊n/k⌋

≤

− l

1/h

+ ϵn,

h=1

which is the desired bound as max(k,l) = k in this case. For l &gt; (1 − δ/2)n, by definition, we have log L≥n,kl ≤ log Ln,k≥(1−δ/2)n. Applying (1) to γ0 = δ,γ0′ = 1 − δ/2, we have that there exists N3 = N3(δ) = N3(ϵ) such that for all n &gt; N3, we have

 k

 

⌊(n−k)/ max(k,(1−δ/2)n)⌋

log L≥n,k(1−δ/2)n ≤

1/h

h=1

+

n ⌊(n + ((1 − δ/2)n − k)+)/max(k,(1 − δ/2)n)⌋

− (1 − δ/2)n

+

+ (ϵ/2)n.

Note that the first term is 0 since n − k &lt; (1 − δ/2)n and the second term ≤ n−((1−δ/2)n ≤ (δ/2)n. For the above proof, we may shrink δ to make it &lt; ϵ and then the above discussion shows that for all l ≥ (1 − δ/2)n, we have the desired bound

log L≥n,kl ≤ log Ln,k ≤ ϵn.

Now we only remain to consider k ≥ δn and min{δ,ϵ/2}n ≤ l &lt; (1 − δ/2)n and this case follows from (1). □

6. The fine holonomy bound

In this section, we arrive at our first main holonomy bound (Theorem 6.0.2), which we prove by revisiting the method in [CDT21, § 2.5] and enhancing it by the (standard) results of § 3 and § 4. This elementary treatment of our bound suffices for the proof of Theorems A and C and for all our other applications in this paper. Later, in § 7 and § 8, we will prove other holonomy bounds, some of which involve a Bost–Charles double integral that is theoretically smaller than the rearrangement integral in (6.0.15); however, we will find in Remark 8.1.17 and § 8.3 the difference to be negligibly small in practice. For our default treatment we have opted to highlight the increasing rearrangement feature which occurs, under a probabilistic interpretation, simultaneously in the top and bottom quantities in the holonomy quotient (6.0.10).

In order to state our holonomy bound, we first define (following Lemma 5.0.4) a function to measure up the additional contributions to the coefficient denominators in our multivariable evaluation module under including the integrals of our original set of functions, as discussed in § 5. (In the statement of Theorem 6.0.2, these will be the functions fi of the form (6.0.9) with ei &gt; 0.)

Definition 6.0.1. For 0 ≤ max{u,1} ≤ v and w ≤ v, set

 

 

⌊(t−1)/ max(1,w)⌋

1

v

Iuv(w) :=

max{t − w,0}dt +

1/h

dt





min{u,1}

max{u,1}

h=1

v

t ⌊(t + max(0,w − 1))/max(1,w)⌋

− w,0 dt.

+

max

max{u,1}

We now have:

Theorem 6.0.2. Consider two positive integers m,r ∈ N&gt;0, a nonnegative integer vector e := (e1,...,em) ∈ Nm, and an m × r rectangular array of nonnegative real numbers

b := bi,j 1≤i≤m,1≤j≤r, all of whose columns have the form

j+1,j = ··· = bm,j =: bj, ∀j = 1,...,r, (6.0.3) for some uj ∈ {0,1,...,m} depending on the column. Let

0 = b1,j = ··· = bu

j,j &lt; bu

σi := bi,1 + ... + bi,r, i = 1,...,m be the i-th row sum, and define

1 m2

τ♭(b) :=

m

1 m2

(2i − 1)σi = σm −

i=1

r

u2jbj ∈ [0,σm]. (6.0.4)

j=1

and, with Iξm(ξ) as in Definition 6.0.1,

m

ei Iξm(ξ) . (6.0.5) Define, finally,

τ♯(e) := (2/m2) min

ξ

ei + max

1≤i≤m

ξ∈[0,m]

i=1

τ(b;e) := τ♭(b) + τ♯(e). (6.0.6)

Consider a sequence of holomorphic mappings φ0,...,φl : (D,0) → (C,0) with derivatives (conformal sizes) satisfying

|φ′0(0)| &lt; |φ′1(0)| &lt; ··· &lt; |φ′l(0)| and |φ′l(0)| &gt; emax(σ

m,τ(b;e)). (6.0.7)

Accordingly, partition the segment [0,m] by introducing the division point parameters

0 = γ0 &lt; ··· &lt; γl &lt; γl+1 = m, and use these choices to define an L1 function by piecewise patching the functions log |φk| on the circle T according to the linear scaling of [0,1) to [γk/m,γk+1/m):

gφ,γ : [0,1) → R ∪ {−∞}, gφ,γ(t) := log φk e2πi

(6.0.8)

mt−γk

γk+1−γk on t ∈ [γk/m,γk+1/m).

If there exists an m-tuple f1,...,fm ∈ Q x of Q(x)-linearly independent formal functions with denominator types of the form

∞

xn nei[1,...,bi,1 · n]···[1,...,bi,r · n]

, ai,n ∈ Z, (6.0.9)

fi(x) = ai,0 +

ai,n

n=1

such that fi(φk(z)) ∈ C z is the germ of a meromorphic function on |z| &lt; 1 for all pairs i = 1,...,m and k = 0,...,l, then

l

1

γk2 log |φ′k(0)|

1 m

2t · gφ∗,γ(t)dt +

|φ′

k−1(0)| log |φ′

0

k=1

m ≤

l(0)| − τ(b;e)

(6.0.10)

l

1

1

γk2 log |φ′k(0)|

1 m

max(gφ,γ(s),gφ,γ(t)) dsdt +

|φ′

k−1(0)| log |φ′

0

0

k=1

=

.

l(0)| − τ(b;e)

If moreover all functions fi are a priori assumed to be holonomic, the assumption |φ′l(0)| &gt; emax(σ

m,τ(b;e)) on φl in equation (6.0.7) can be relaxed to |φ′l(0)| &gt; eτ(b;e). Here, in g∗, we use the notation from (2.4.1) of the increasing rearrangement function of g. This is why we will often refer to quantities like 0 1 2t · g∗(t)dt =

[0,1]2 max(|g(s)|,|g(t)|) dsdt as to rearrangement integrals.

- Remark 6.0.11 (Musical Notation). In the notation of Theorem 2.5.1, we have τ(b) = τ♭(b) = τ(b;0). Our reason for the musical notation is to think of τ =

τ♭(b) as the main reduction (flattening) of cruder values such as the value τ = σm from [CDT24] when we remove the powers ne from (7.0.1), and of τ♯(e) as the extra term from adding those integrations to the original list of functions. △

- Remark 6.0.12. In Theorem 6.0.2 (and all the other similar theorems that we prove), we may formally relax the denominator type (6.0.9) to allow for the looser form:


ne

[1,...,bi,1 · n + ci,1]···[1,...,bi,r · n + ci,r], (6.0.13) for any fixed set of integers ci,j. This follows upon applying the original statement of our theorem where all the nonzero bi,j are changed to bi,j+ε, for some sufficiently small positive number ε &gt; 0. This subsumes the denominator type (6.0.13) for all but finitely many n, and any finite initial string of coefficients can be made to have

i

any given denominator type by scaling. Then one takes the limit ε → 0, after noting that the bounds always depend continuously on the bi,j. △

As the special case l = 0 of a single analytic map φ, we record the extension of the bound (2.5.5):

Corollary 6.0.14. Assume the same conditions and notation as in Theorem 6.0.2, but consider more simply a single holomorphic mapping φ : (D,0) → (C,0) satisfying |φ′(0)| &gt; eτ(b;e) and such that the pullbacks φ∗fi are meromorphic functions on the open unit disc, that is, φ∗fi ∈ M(D). If either |φ′(0)| &gt; eσ

, or if all functions fi are holonomic, then

m

1

2t · (log |φ(e2πit)|)∗ dt log |φ′(0)| − τ(b;e)

log (max(|φ(z)|,φ(w)|) µHaar(z)µHaar(w) log |φ′(0)| − τ(b;e)

- m ≤ T2


0

=

. (6.0.15)

Remark 6.0.16. The a priori holonomicity cannot be dropped if we only assume |φ′(0)| &gt; eτ(b;e). More precisely, for any given datum (b;φ) in the statement of Corollary 6.0.14 (the case of a single map φ in Theorem 6.0.2), except now with assuming the opposite inequality |φ′(0)| ≤ eσ

, a simple inductive construction demonstrates the following. If there is at least one m-tuple of Q(x)-linearly independent formal functions {fi} obeying the arithmetic and analytic conditions of the datum (b;φ), then there are continuum-many such m-tuples; this in particular implies non-holonomic such functions.

m

To see the claim, upon keeping fixed f1,...,fm−1, it suffices to show that fm ∈ Q x has continuum-many valid coefficient options am,• ∈ Z in the form (6.0.9) with em = 0, under which the pulled back power series cnzn := fm(φ(z)) ∈ C z has sub-exponentially small coefficients |cn| = exp(o(n)). (Compare with [BC22, § 6.4.2], [P´ol1923, § 6], or [Rob68, § 5].) We show that each successive coefficient am,n ∈ Z has at least two valid options after all the preceding coefficients am,0, ..., am,n−1 have already been selected. This follows upon recursively expressing cn = µnam,n − Pn (am,0,...,am,n−1) with coefficient

- h
- i=1


µn := φ′(0)n

[1,...,bm,i · n]

of sub-exponential growth by the prime number theorem, and Pn ∈ C[x0,...,xn−1] polynomials that depend on the map φ. This gives the two distinct valid options am,n ∈ {⌊Pn(am,&lt;n)/µn⌋,⌊Pn(am,&lt;n)/µn⌋ + 1}, and altogether a construction of a set of fm ∈ Q x with cardinality 2#N = #R. △

An essential technical feature in this section, and ultimately in the proofs of both Theorems A and C, is the term τ♯ accommodating added integrals to the principal denominators shape of Theorem 2.5.1. We describe this feature on a few examples.

- Basic Remark 6.0.17. To revisit the simplest example from Basic Remark 2.6.3, let us compute the quantity τ(b;e) with


b = (0,0)t, e = (0,1). Clearly τ♭(b) = 0, and we easily compute that

3 + (ξ − 1)2 2

- 1

- 2


- 3

- 4


τ♯(e) =

min

=

,

ξ∈[0,2]

attained at the midpoint ξ = 1. Hence we find the same value τ(b,e) = τ♭(b) + τ♯(e) = 3/4 as when we use the cruder scheme

b = (0,1)t, e = (0,0), τ♭(b) = 3/4, τ♯(e) = 0, and no improvement is made over § 2.5 in this example.

In a moment, we will revisit and refine the Diophantine approximation framework of [CDT21, § 2.1]. In that framework on our running example, we have auxiliary functions (replicated to many variables) of the form P(x) + Q(x)log(1 − x), where P,Q ∈ Z[x] are polynomials of degrees less than D. By the discussion in § 3.3.7, the lowest order monomial βxn of any such function is necessarily in degree n ≤ 2D − 1, where the equality is attained uniquely by the Hermite–Pade´ approximants which are essentially given by Legendre polynomials. Our proof scheme combines an analytic upper bound on the coefficient β ∈ Q× with the arithmetic lower bound |β| ≥ 1/den(β) by the reciprocal of the denominator of the nonzero rational number β. We can directly see why in this case the finer denominators of log(1 − x) = − ∞k=1 xk/k do not give any extra help in the arithmetic lower bound |β| ≥ 1/den(β). The denominator of the xn coefficient β ∈ Q is estimated by the lowest common multiple of all integers from the interval [n−D,n] ⊃ [n/2,n]. As [n/2,...,n] = [1,...,n] (for every integer k ∈ [1,n] has a unique 2-power multiple fitting into (n/2,n]), this in the situation is equal to the lowest common multiple [1,...,n] of the full initial string of integers: the estimate that we get from using [1,...,k] instead of k as the coefficients denominators in the function f(x) = log(1 − x). We also see that the finer denominators are expected to make a difference once we have at least m ≥ 3 functions, as already [2n/3,...,n] is substantially smaller than [1,...,n]. (See also Basic Remark 5.0.2.) △

Remark 6.0.18. Using a refined pair b ∈ Mm×r(N) with an e ∈ Nm instead of a crude concatenation with e ⇝ 0 may not always give an improvement in the estimate of Theorem 6.0.2. Consider the case m = 3 with the situation with the proof of Theorem 2.7.2, but with the finer types

b = (0,0,1)t, e = (0,1,0),

giving a template of three functions with denominator types xn,

xn [1,...,n]

xn n

,

. (6.0.19)

This choice for the array (b;e) has τ♭(b) = τ♯(e) = 5/9, with the latter reaching the minimum over the whole interval ξ ∈ [3/2,2]. But the type (6.0.19) is also covered by the cruder choice

b0 := (0,1,1)t, e0 = (0,0,0), that we made for the proof of Theorem 2.7.2, and this basic choice gives in this case the better value τ(b0;e0) = τ(b0) = 8/9 than τ(b;e) = 10/9. The reason for this is in how the denominators in the leading order coefficients of the auxiliary functions end up getting estimated in the proof of Theorem 6.0.2; the rate τ♭(b) + τ♯(e) serves as an upper bound, and that upper bound estimation turns out to be strict and lossful in the example at hand. We do not know whether or not the upper bound is an equality in the m = 14 case that we ultimately devise for the proof of Theorem A, but we expect it to be a fairly sharp denominator estimate, and possibly an equality. △

Example 6.0.20. We give one final example, which we will use in § 6.8 to complete the proof of Theorem 2.8.4. For the case

  

  , e = (0,0,1,0)

0 0 0 2

b =

- 0 2
- 1 2


relevant to a set of four functions with denominator types xn,

xn [1,...,2n]

xn n[1,...,2n]

xn [1,...,n][1,...,2n]

, (6.0.21) we have

,

,

37 16

7 16

21 8

τ♭(b) =

, τ♯(e) =

= 2.625, with the 7/16 value being attained on the identical interval minimizer ξ ∈ [2,3]. But even the intermediate crude choice

, τ(b;e) =

  , e0 = (0,0,0,0),

  

0 0

- 0 2
- 1 2
- 1 2


b0 =

that minimally covers the types (6.0.21) within the framework of Theorem 2.5.1 highlighted for the introduction, already gives

1 16

21 8

(1 · 0 + 3 · 2 + 5 · 3 + 7 · 3) =

τ(b0;e0) = τ(b0) =

= 2.625.

In this case the value is the same, similarly to the situation in Basic Remark 6.0.17. △

In contrast to the examples above, exploiting a refined pair (b;e) does often lead to strictly better results than are possible by capping up to some cruder e = 0 scheme. This is in particular true for the proof Theorem A laid out in § 13. There we have a local system of rank m = 14 with added integrals, meaning ei = 1 for six of the indices, and ei = 0 for the remaining eight indices. Such a vector has τ#(e) = 27/80 after a simple computation (13.0.5). Overall the fine τ(b;e) used computes to 191/49 + 27/80 = 16603/3920 = 4.235459.... But with e = 0 types in this example we do not get a better estimate than the rather poor 865/196 = 4.413265... of Remark 13.0.7.

6.1. Horizontal integration. Our proof scheme follows precisely the d → ∞ asymptotic method that we originally devised for our first solution [CDT21, route § 2.5] of the unbounded denominators conjecture. This was the idea that we dubbed a cross-variables integration, where the given single-variable functions fi(x) were replicated in d → ∞ splitting variables to form, using the Dirichlet box principle, a nonzero auxiliary function

### 1 ···xk

ci,k xk

(xd) ∈ Q x1,...,xd ∖{0},

### (x1)···fi

d fi

F(x1,...,xd) :=

d

1

1

d

i∈{1,...,m}d k∈[0,D]d∩Zd

(6.1.1) with integer coefficients ci,k ∈ Z of sub-exponential asymptotic size

|ci,k| = exp(od→∞(dD)),

but yet with F(x1,...,xd) vanishing to almost the highest conceivable order α at x = 0. Curiously enough, in this scheme the Nevanlinna characteristic growth

term T log+ |φ|µHaar arose not as a circle integral per se (although the latter is also possible, by either [CDT21, § 2.3 or § 2.4], or by our discussion based [BC22]

and [CDT24] in § 7 below); but rather — by the standard Large Deviations bound mandating20 that the low discrepancy set D(z) &lt; ϵ on the high-dimensional torus Td has measure at least 1 − Ce−cϵ

4d once d ≥ d0(ϵ) — from the preponderant growth rate of the pulled-back monomials φ(z1)k

### ···φ(zd)k

. This is why we would describe such an approach as doing an integration in a cross-variables way, or “horizontally” if one pictures the dimension versus degree versus T (the complex analysis in any one fixed variable) aspects in the Diophantine approximation construction.

1

d

One of the main findings of the present paper is a certain combination of § 3 and § 4 which allows to actually improve the meaning here of the “highest conceivable vanishing order” α in (6.1.1). In the more rudimentary treatment in [CDT21, § 2], we had only α = mdD/e−od→∞(dD) in the parameter count for the number of linear equations to be solved in the unknown variables ci,k; this owes to the ed : 1 asymptotic volumes ratio for a standard high-dimensional simplex to its largest embedded subcube. We now explain how Corollary 3.1.11, on the commutativity with Cartesian products of the formation of the vanishing filtration jumps sets, and the measure concentration material § 4 work together to improve this vanishing order to α = mdD/2 − od→∞(dD). For simplicity, since we will anyway need this later on for the general form of Theorem 6.0.2, we assume the strongest form of the Cartesian power structure (based on the holonomicity of the fi): Lemma 3.2.14, stemming from the Chudnovsky–Osgood theorem coupled to Corollary 3.1.11.

- 6.1.2. The Thue–Shidlovsky idea. This Lemma 3.2.14 ensures that the nonzero


### 1 ···xn

power series (6.1.1) has to posses a nonzero monomial β xn = β xn

d with

1

d

- n = (n1,...,nd) ∈ [0,(m + δ)D]d, for any δ &gt; 0 and d, once D ≫δ,d 1. Therefore, in the linear system to solve for the total vanishing order in the Thue–Siegel lemma, we need not be concerned with the broad simplex region |n| &lt; α, but instead we can simply vanish the coefficients of xn for all n ranging over the hypercube [0,(m − δ)D]d (clearly, this is the hypercube of the maximal conceivable size in the parameter count), as well as for all n outside of the low discrepancy part of the slightly bigger hypercube [0,(m + δ)D]d (allowing us to also use the measure concentration for the component set of the vector n). It is essential here for the application of Theorem 4.2.1 to take δ &gt; 0 sufficiently small in terms of the discrepancy parameter ϵ; then the parameter count goes through. (This step is contained in Lemma 6.2.6.) The upshot is that in this construction, as ϵ → 0 (even-


### 1 ···xn

tually: after D → ∞,d → ∞,δ → 0), all the lowest order monomials β · xn

d

1

d

in F(x1,...,xd) have their exponent vectors (n1,...,nd) asymptotically close to some ordering of the set {jmD/d : 0 ≤ j &lt; d}. In particular, the total vanishing order is indeed close to mdD/2.

It is this improvement over the mdD/e of [CDT21, Lemma 2.1.2] that recovers the e ⇝ 2 coefficient refinement under the elementary asymptotic framework of [CDT21, § 2]. At this point, the Thue–Shidlovsky argument further supplies

20This is just a restatement of Theorem 4.2.1 which we treated in detail in § 4. Indeed, the exponential function establishes an isomorphism of the measure spaces ([0, 1]d, µLebesgue) and (Td, µHaar), under which the box discrepancy functions correspond.

two similar, and equally crucial, improvements on both the top and bottom of the fraction (2.2.3).

We next introduce these two improvements in turn, showcasing to the case of Corollary 6.0.14 for simplicity, following which we start on the proof of the general Theorem 6.0.2.

- 6.1.3. The archimedean sharpening. Firstly, this asymptotic scheme allows by elementary methods to improve the T log+ |φ|µHaar integral to the strictly smaller


quantity 0 1 t · (log |φ(e2πit)|)∗ dt. We have remarked already in [CDT21, § 2.3.3] that some improvement in the holonomy bound can be made by exploiting that, by

Theorem 4.2.1 again, the monomials exponents k in (6.1.1) can be constricted to the low discrepancy part of the hypercube [0,D]d. In concrete heuristic terms, this means that as d → ∞, the exponents vectors (k1,...,kd) in (6.1.1) can be considered as being close to some ordering of the set {jD/d : 0 ≤ j &lt; d}. In this way, upon noting that the largest value of φ(z1)k

### ···φ(zd)k

over all these orderings occurs when (k1,...,kd) is arranged in the same way as (|φ(z1)|,...,|φ(zd)|), we find the rearrangement integral

1

d

1

t(log |φ|)∗(t)dt =

0

- 1

- 2 T2


log (max(|φ(z)|,|φ(w)|)) µHaar(z)µHaar(w) (6.1.4)

precisely in the refined preponderant growth rate based on the uniform distribution of not only the torus points z ∈ Td, but also of the monomials exponent vector k. An illustration of the saving thus made is in the explicit example of Figure 8.1.15.

- 6.1.5. The arithmetic sharpening. To the uniform distribution of the leading order

jet exponents n of F(x1,...,xd), we can add yet another elementary application of the Law of Large Numbers: without changing (broadly speaking) the asymptotic size of the parameter count, we can insist that the m function species occur with equal frequency 1/m in all the split-variable products fi

1

(x1)···fi

d

(xd) in the make up of (6.1.1). In other words, we can assume that d ≡ 0 mod m and that the summation multi-index i in (6.1.1) is constricted to have each index i0 ∈ {1,...,m} arise d/m times as a component of i. This permits us to integrate over the m different denominator types of our m function species, under our condition on the denominators cap array b, and we find precisely (2.5.6) as the counterpart of (2.4.2).

- 6.2. The auxiliary construction. We start here the proof of Theorem 6.0.2.


In the case that all fi are a priori holonomic functions, we have the following improvement on [CDT21, Lemma 2.1.2].

For d ∈ N&gt;0 and ϵ ∈ (0,1], we denote by

Pϵd := t ∈ [0,1]d : D(t) &lt; ϵ ⊂ [0,1]d (6.2.1) the ϵ-discrepancy part of the d-dimensional hypercube, with D : [0,1]d → [0,1] being the normalized discrepancy function of Definition 4.1.1. The image of this set under the analytic isomorphism exp : [0,1)d → Td, t  → e2πit will be denoted by Tϵd ⊂ Td. In these notations, a cruder form of Theorem 4.2.1 can be restated as the double limits

µLebesgue(Pεd) = 1, lim ε→0

lim

lim

lim

ε→0

d→∞

d→∞

µHaar(Tεd) = 1. (6.2.2)

In the following, we fix an m ∈ N&gt;0 and restrict the asymptotic parameter d ∈ N&gt;0 to the integers ≡ 0 mod m. For the plan outlined in § 6.1.5, we restrict the multiindex i in (6.1.1) to the equidistributed set

Vmd := {i : ∀i ∈ {1,...,m}, #{h ∈ {1,...,d} : ih = i} = d/m} ⊂ {1,...,m}d.

(6.2.3) This set still has the asymptotically full size md−o(d):

Lemma 6.2.4. Under our standing assumption d ≡ 0 mod m, we have

d + m − 1 m − 1

d

#Vmd =

&gt; md

. (6.2.5)

d m,..., md

Proof. The m-fold expansion md = (1 + ... + 1)d =

d j1,...,jm

j∈Nm |j|=m

has d+mm−−11 terms, the maximal of which is the central multinomial coefficient with j1 = ··· = jm = d/m. □

Our Thue–Siegel construction (step (ii) of the general outline from § 2.12) is the following. Lemma 6.2.6. Suppose we have m holonomic power series f1,...,fm ∈ Q x . Assume that each fi(x) has denominators of the crude type

∞

xn An+1[1,...,Bn]σ

, for some A ∈ N&gt;0, B,σ ∈ N (6.2.7)

ai,n

fi(x) =

n=0

and converges on a complex disc |x| &lt; ρ, for some ρ ∈ (0,1). There exists a function

d0 : N3 × (0,1) × (0,1) → N such that the following holds.

For each ϵ ∈ (0,1), there is a δ = δ(ϵ) ∈ (0,ϵ), such that for all d ≥ d0(A,B,σ,ρ;ϵ) with d ≡ 0 mod m, there exists asymptotically for D → ∞ a nonzero d-variate formal function F(x) of the (6.1.1) form

d

ci,k xk

(xs) ∈ Q x ∖ {0}, (6.2.8)

fi

F(x) =

s

s=1

i∈Vmd k/D∈Pϵd∩Zd

with ci,k ∈ Z integers, all bounded in absolute value by |ci,k| &lt; eϵdD, and such that the power series expansion F(x) = bnxn of (6.2.8) obeys the following main requirement:

All the minimal order monomials βn xn in (6.2.8) have an exponent vector n satisfying n/((m + δ)D) ∈ Pϵd.

(6.2.9)

(⋆)

Note that (⋆) implies in particular that βn ̸= 0 for at least one such n in the set ((m + δ)D)Pϵd ∩ Zd.

Before we proceed with the proof, we collect some consequences of our condition (⋆). In the following, we will consider ϵ ∈ (0,1/4] which in the end will be let to approach zero. Throughout this § 6, we will write

α := mdD/2. (6.2.10)

This notation reflects a related use of α as a vanishing parameter in [CDT21, § 2], see for example [CDT21, Lemma 2.1.2(1)]. In that previous paper, we (asymptotically) took α to be (of order) mdD/e ∼ m(d!)1/dD, which here we improve to mdD/2.

Corollary 6.2.11. In Lemma 6.2.6, we have

ordx=0F(x) ∈ [(1 − 2ϵ)α,(1 + 2ϵ)2α]. (6.2.12)

Every multi-index k = (k1,...,kd) in (6.2.8) has maxdj=1 kj ≤ md2α and admits a permutation ψ = ψk of {1,...,d} such that kψ(1) ≤ ··· ≤ kψ(d) and

2αj md2 −2ϵα/(md) ≤ kψ(j) ≤ (1+ϵ)

2αj md2

+4ϵα/(md), ∀j ∈ {1,...,d}. (6.2.13) Further, every exponent n = (n1,...,nd) of minimal total order

n := |n| = ordx=0F(x) in the Taylor series of F(x) ∈ Q x has a permutation π of {1,...,d} such that nπ(1) ≤ ··· ≤ nπ(d) and

2αj/d2 − 2ϵα/d ≤ nπ(j) ≤ (1 + ϵ)2αj/d2 + 4ϵα/d, ∀j ∈ {1,...,d}, (6.2.14) and for all u,v ∈ [0,1] with u ≤ v it satisfies

(1 − 2ϵ)(v2 − u2)α ≤

nπ(j) ≤ (1 + 2ϵ)2(v2 − u2)α. (6.2.15)

ud≤j&lt;vd

Proof. The partial degrees bound (6.2.13) is tautologically a rewriting of our definition (6.2.10), but it is used to organize the analysis around the leading asymptotic parameter α. The estimate (6.2.12) follows from (6.2.9) upon noting that the ex-

pected value E[t ∈ [0,1]] = 0 1 tdt = 1/2, which by the Koksma–Hlawka inequality or an elementary bit of computation shows the implication

t ∈ Pϵd =⇒

d

tj ∈ [d/2 − ϵd,d/2 + ϵd]. (6.2.16)

j=1

In detail, the upper bound in (6.2.12) is by the chain of trivial estimates |n| ≤ (m+ δ)D(d/2+ϵd) ≤ (1+ϵ)mD(d/2+ϵd) &lt; (1+2ϵ)mD(d/2+ϵd) = (1+2ϵ)(2α/d)(d/2+ ϵd) = (1 + 2ϵ)2α implied by (6.2.16) for all the nonzero monomials βnxn (which form a nonempty set!) in (⋆). The lower bound is similar with using |n| ≥ (m + δ)D(d/2 − ϵd) &gt; mD(d/2 − ϵd) = (2α/d)(d/2 − ϵd) = (1 − 2ϵ)α from (6.2.16) for all nonzero monomials βnxn in (⋆), and the proof of (6.2.15) is the same.

For an arbitrary n from the leading order |n| = ordx=0F(x) jet (⋆), take a permutation π with nπ(1) ≤ nπ(2) ≤ ··· ≤ nπ(d). For the lower bound in (6.2.14), remark that the interval [0,nπ(j)] contains at least the j elements nπ(1),...,nπ(j) of the component set {nj}. As n ∈ ((m + δ)D)Pϵd, the definition of discrepancy mandates that the interval [0,nπ(j)] = ((m + δ)D) · 0,nπ(j)/((m + δ)D) contains at most

nπ(j)d/((m + δ)D) + ϵd &lt; nπ(j)d/(mD) + ϵd = nπ(j)d2/(2α) + ϵd

of the components of n. Hence

j ≤ nπ(j)d2/(2α) + ϵd, giving the claimed lower bound on nπ(j).

For the upper bound in (6.2.14), the interval

nπ(j),((m + δ)D) = ((m + δ)D) · nπ(j)/((m + δ)D),1 contains at least the d − j + 1 elements nπ(j),...,nπ(d) of the component set {nj} of our n ∈ ((m + δ)D)Pϵd. Thus, as before,

d − j + 1 ≤ d · 1 − nπ(j)/((m + δ)D) + ϵd

≤ d − nπ(j)d/((1 + ϵ)mD) + ϵd = d − nπ(j)(1 + ϵ)−1d2/(2α) + ϵd completing the proof of (6.2.14). Finally, the bounds (6.2.13) follow by the same proof. □

- 6.3. The box principle step: proof of Lemma 6.2.6. Our proof combines the classical Thue–Siegel lemma [BG06, Lemma 2.9.1] and Lemma 3.2.14 on the functional bad approximability combined with the product structure of the vanishing filtration jumps, following the plan we laid out in § 6.1.2.


Proof of Lemma 6.2.6. The first parameter to consider is the ϵ that we use to measure the discrepancy from µLebesgue,[0,1) or µHaar; this will be the last parameter which we let approach 0 in the proof. Then, in terms of the exponential decay rate function κ(ϵ) := ϵ4/300 &gt; 0 in Theorem 4.2.1, we take any δ ∈ (0,ϵ) small enough to have

m − δ m + δ

4/300. (6.3.1)

&gt; e−κ(ϵ) = e−ϵ

We then set up a linear system of M ≤ 2((m − δ)D)d linear equations in the N = (m − od→∞(1))D)d unknown coefficients ci,k in the function template form (6.2.8), by requiring that in the Taylor series expansion

d

βn xn, (6.3.2)

ci,k xk

F(x) =

fi

(xs) =

s

s=1

i∈Vmd k/D∈Pϵd∩Zd

n∈Nd

all coefficients βn vanish whenever either maxdj=1 nj ≤ (m−δ)D or n ∈/ (m+δ)D·Pϵd. Once the dimension d ≫ϵ,δ 1 is sufficiently big, Theorem 4.2.1 and Lemma 6.2.4 show that the number N of free parameters ci,k in our linear system will exceed the quantity

N &gt; (m − δ/2)D d &gt; 2 (m − δ)D d ≥ M. (6.3.3) In the Siegel lemma, this gives a Dirichlet exponent

M N − M

1

= od→∞(1). (6.3.4)

&lt;

d

1 2 · mm−−δ/δ2

− 1

For the height of our linear system, a simple estimate based on the prime number theorem shows that the system can be expressed into the form A · y = 0, to be solved nontrivially for an integer vector y ∈ ZN of a small height, with some M × N integer matrix A ∈ MM×N(Z) whose entries are bounded in absolute value by C0(A,B,σ,ρ)α. Here, C0(A,B,σ,ρ) is a simple computable function, immaterial to us, in the parameters A,B,σ,ρ that we assume for the form (6.2.7)

of the functions fi(x) (archimedeanly convergent on |x| &lt; ρ). At this point (6.3.4) and [BG06, Lemma 2.9.1] prove that, once d ≫ϵ,δ 1 and then D ≫d 1, there exists a nonzero formal function F(x) ∈ Q x ∖ {0} of the form (6.3.2), in which all coefficients ci,j ∈ Z on the left-hand side are rational integers smaller than eϵdD in absolute value, and having on the right-hand side the vanishing of all βn = 0 with n ∈/ (m + δ)D · Pϵd, as well as for all n ∈/ [0,(m − δ)D]d.

The desired property (⋆) (see Equation 6.2.9) now follows by Lemma 3.2.14, applied with ε := δ/2, after noting our assumption that f1,...,fm are holonomic functions. □

The condition in Lemma 6.2.6 that all fi are holonomic functions is met by the hypotheses in Theorem 6.0.2 currently under proof. Indeed, an a priori holonomicity is either directly an assumption, or else the stronger positivity condition (6.0.7) is imposed. By Andr´e’s holonomicity criterion (Corollary 2.6.1, also outlined in § 2.12, and completely proved in the self-contained § B), upon applying

to fi(x) the differential operator xdxd ei to remove the extra ne

terms from the denominators of (6.0.9) (and observing that, thanks to the chain rule, the d/dx derivation preserves the meromorphicity condition φ∗l fi ∈ M(D)), the condition log |φ′l(0)| &gt; σm ≥ bi,1 + ... + bi,r by itself forces fi to be a holonomic function.

i

This places us into a position to apply Lemma 6.2.6. In the following, we will fix an “auxiliary function” F(x) ∈ Q x ∖ {0} supplied by that lemma, and write δ := δ(ϵ) for the δ ∈ (0,ϵ) under the thesis of the lemma. At the end of the proof we will let, in this order, D → ∞, d → ∞, and ϵ → 0, remembering that the latter also in particular makes δ → 0.

- 6.4. Seeding. Consider now a nonzero minimal order monomial β xn in F(x).


Thus β := βn ∈ Q× is a nonzero rational number of a certain denominator cap inherited from (6.0.9), that we will study in § 6.6 below, and the exponent n =

(n1,...,nd) ∈ ((m + δ)D)Pϵd with δ &lt; ϵ has n := |n| = n1 + ... + nd ∈ [(1 − 2ϵ)α,(1+2ϵ)2α] by Corollary 6.2.11. Until the end of the proof, we fix this minimal

order exponent n, and then upon relabeling the variables x1,...,xd, we may and will assume that n1 ≤ n2 ≤ ··· ≤ nd.

We turn now to the piece of the argument — which we omitted from the introductory sketch § 6.1 (but we briefly described in § 2.13.10 of our general introduction), — needed to get the stronger bound (6.0.8) in place of the more basic special case (6.0.15). The idea is to partition the indexing set {1,...,d} into l+1 groups so as to use the map φk in the analytic variable zj for the case γk/m ≤ j/d &lt; γk+1/m, for k = 0,...,l, with the understanding that γl+1/m = 1 and equality is meant on the right-hand side condition for k = l. Let Φ : Dd → Cd be the diagonal map thus defined from using φk(zj) for its jth coordinate function, where k = k(j) ∈ {0,...,l} is uniquely determined by j ∈ {⌈γkd/m⌉,...,⌈γk+1d/m⌉ − 1} (and k = l for j = d). This is a holomorphic mapping with Φ(0) = 0, and — clearing a common holomorphic denominator for the meromorphic functions fi(φk(z)), 1 ≤ i ≤ m, 0 ≤ k ≤ l, — there is a holomorphic function h ∈ O(D) with h(0) = 1 and

G(z) := h(z1)···h(zd) · (Φ∗F)(z) ∈ O Dd (6.4.1)

holomorphic on some neighborhood of the closed unit polydisc. By construction, the zn coefficient of G(z) equals21

  

  

  log φ′k(0)

  , (6.4.2)

′

l

[zn]{G(z)} = β · exp

nj

k=0

m ≤j&lt; dγmk+1

dγk

where the dash in the inner summation is to remind us that for k = l the term j = d is supposed to also be included into the sum. By Lemma 6.2.11, the inner sum over j satisfies

α m2 ≤

α m2

nj ≤ (1 + 2ϵ)2(γk2+1 − γk2)

(1 − 2ϵ)(γk2+1 − γk2)

. (6.4.3)

m ≤j&lt; dγmk+1

dγk

- 6.5. Equidistribution. There are at least two ways [CDT21, § 2.4 or § 2.5] to handle the archimedean growth term in a manner compatible with our finer analysis. The Vandermondian damping factors of [CDT21, § 2.5] are based directly on the Cauchy formula, and are more in line with the cross-variables integration technique that we exploit to carry out § 6.1.3 and § 6.1.5. The Poisson–Jensen method [CDT21, § 2.4] is based on a lexicographical induction lemma [CDT21, Lemma 2.4.1] suggested to us by Andre´; this approach is closer in spirit to our treatment in § 8. The third proof [CDT21, § 2.3] of our original holonomicity theorem for the solution of the unbounded denominators conjecture does not seem to apply to the present refinement.


Our choice hence will be to stick to the Vandermondians method for the details of the current section (nevertheless referring to [CDT21, § 2.5.1] for some of basic and well-known facts of potential theory).

6.5.1. Vandermondians. To set up our damping factor, we collect here some basic facts from the logarithmic potential theory in the complex plane. Given (a block of) variables z = (z1,...,zd), we define





- 1 z1 z12 ··· z1d−1
- 1 z2 z22 ··· z2d−1


∈ Z[z1,...,zd] ∖ {0}. (6.5.2)

(zi − zj) = det

- V (z) := i&lt;j


 

 

. . . ··· . 1 zd zd2 ··· zdd−1

- As in [CDT21, § 2.5.1], we note:


- Lemma 6.5.3 (Fekete). The supremum of |V (z)| = 1≤i&lt;j≤d |zi−zj| over the unit

polycircle z ∈ Td is equal to dd/2, with equality if and only if the points z1,...,zd are the vertices of a regular d-gon.

- Lemma 6.5.4 (Bilu). There are functions c(ε) &gt; 0 and d0(ε) ∈ R such that, for every ε ∈ (0,1], if d ≥ d0(ε) and z = (z1,...,zd) ∈ Td is a d-tuple with discrepancy D(z) ≥ ε, then


2

|zi − zj| &lt; e−c(ε)d

|V (z)| =

### . (6.5.5)

1≤i&lt;j≤d

21Formally exponentiating the additive notation, choosing any branch for the logarithm.

Proof. See the proof in [CDT21, Lemma 2.5.8], which in turn is closely based on Bombieri and Gubler’s treatment [BG06, page 103] of Bilu’s equidistribution theorem for points of small canonical height on linear algebraic tori. □

At this point, we fix an ϵ &gt; 0 and a δ ∈ (0,ϵ) until the end of the proof, and we assume d ≥ d0(ϵ,δ).

- 6.5.6. Holomorphic dampener. We suppose now the {1,...,d} partitioning into l+1 consecutive blocks from § 6.4, and we write z = z(0),...,z(l) for the corresponding


variable blocks. Explicitly, z(k) enlists, in increasing labels, the variables zj where γkd/m ≤ j &lt; γk+1d/m, and the end term j = d is assumed to be included in the case k = l. Following [CDT21, § 2.5.14], we will dampen the integrand in the Cauchy integral formula for the coefficient (6.4.2) by using the following choice of multivariable holomorphic multiplier:

l

V z(k)

W(z) :=

k=0

M

∈ Z[z] ∖ {0}, (6.5.7)

where M is a large integer parameter to be selected in the proof.

6.5.8. Cross-integration. The idea for the cross-integration is simple. Consider z ∈ Td on the high-dimensional unit torus. If one of our k ∈ {0,...,l} blocks has discrepancy D z(k) ≥ ϵ &gt; 0, Lemma 6.5.4 tells us that the corresponding term V z(k) in (6.5.7) is uniformly22 exponentially small in −d2. This, in combination with Lemma 6.5.3 used as a uniform upper bound on the other factors V z(q) for q ∈ {0,...,l} ∖ {k}, entails that the overall damping factor W(z) decays at the exponential rate −Md2, uniformly in d ∈ N&gt;0 and z(q) : q ∈ {0,...,l} ∖ {k} . This proves that

′(ϵ)Md2, (6.5.9)

{|W(z)|} &lt; e−c

sup

z∈Td ∃k: D(z(k))≥ϵ

with some function c′(ϵ) &gt; 0 depending on ϵ but not on d.

In addition, momentarily using d = d0 + ... + dl to denote the partition of the variable slot cardinalities, Lemma 6.5.3 also implies the uniform exp(o(Md2)) upper bound

l

dMdk k/2 ≤ dMd/2. (6.5.10)

|W(z)| ≤

sup

z∈Td

k=0

The effect of using a multiplier with (6.5.9) and (6.5.10) is roughly the following. Since the monomial exponent vectors k in the make up of G via (6.2.8) have asymptotically uniformly distributed components {kj} ⊂ [0,D], the rearrangement inequality brings out the function (6.0.8) and entails in the limit for the product

- W(z)G(z) to sift out the mean growth rate


1

t · (gφ,γ)∗(t)dt as a uniform z ∈ Td supremum. We will make this into a precise argument below.

exp D

0

22As a function of d ∈ N&gt;0, but for the fixed ϵ &gt; 0.

With this plan in mind, we turn to step (iii) of the general outline from § 2.12. We study analytically the coefficient β ∈ Q× of xn in F(x). To approach it, we express (6.4.2) by a Cauchy integral:

  

  log φ′k(0)

  

  

′

l

β · exp

nj

k=0

m ≤j&lt; dγmk+1

dγk

= [zn]{G(z)}

(6.5.11)

1 ···zn

d+dM

= zn

1+M

d {W(z)G(z)}

W(z)G(z) zn

=

µHaar(z).

2 ···zn

d+dM d

1 zn

2+2M

1+M

Td

Consequently, estimating the latter integrand pointwise by the supremum, we derive an analytic upper bound on the nonzero rational number β ∈ Q×:

  

  sup

  log |φ′k(0)|

  

l

{log |WG|} −

|β| ≤ exp

nj

Td

k=0

m ≤j&lt; dγmk+1

dγk

  

  .

  sup

  log |φ′k(0)| + Oh(1)

l

{log |W(z)F(Φ(z))|} −

≤ exp

nj

Td

k=0

m ≤j&lt; dγmk+1

dγk

(6.5.12)

Here, since |φ′l(0)| &gt; 1 and this is an upper bound, we have legitimately removed the dash proviso in the inner summation over j. We further rework (6.5.12) using (6.4.3)

and apply an Abel summation to obtain (recalling for the boundary terms that γl+1 = m and γ0 = 0), the following bound on log |β|:

l

α m2

(γk2+1 − γk2)log |φ′k(0)| + O(ϵα)

{log |W(z)F(Φ(z)))|} −

≤ sup

Td

k=0

l

γk2 log |φ′k(0)|

α m2

{log |W(z)F(Φ(z)))|} − α log |φ′l(0)| +

+ O(ϵα). (6.5.13)

= sup

|φ′

k−1(0)|

Td

k=1

At this point we follow [CDT21, § 2.5.14] to upper-estimate the supremum term in (6.5.13). From (6.2.8), the triangle inequality yields as a pointwise upper bound over z ∈ Td:

 

 

d

log |F(Φ(z))| ≤ max

kj log |Φj(zj)|

+ O(ϵα) + o(α), (6.5.14)





k/D∈Pϵd∩Zd

j=1

where the splicing notation for the univariate components of the multivariable map (which we defined in § 6.4 above)

Φ(z) =: (Φ1(z1),...,Φd(zd))

uses Φj(zj) := φk(zj) for the unique k = k(j) ∈ {0,...,l} determined by the γ rule spelled out in § 6.4.

- 6.5.15. The numerical integration. Upon infinitesimally scaling down z  → (1 − ε)z the coordinate of the unit disc D, and taking the ε → 0 limit at the very end, we


may and do assume that none of the holomorphic functions φ0,...,φl ∈ O(D) have any zeros lying on the unit circle T.

For ease of notation later, we define Tγd,ϵ := {z ∈ Td : ∀k,D(z(k)) &lt; ϵ}. We denote d(k) := ⌈γk+1d/m⌉ − ⌈γkd/m⌉ the length of the z(k) variable block, and we write z =: e2πis in block form z = (z(0),...,z(l)), so that z ∈ Tγd,ϵ is tantamount to having D(s(k)) &lt; ϵ for every k = 0,...,l. Given a vector w = (w1,...,wd) ∈ Rd, let us admit a slight abuse of notation and denote by w∗ =: (w1∗,...,wd∗) the increasing23 rearrangement vector of the component set of w. By Corollary 6.2.11, the running condition k/D ∈ Pϵd implies

α m

kj∗ = D(j/d) + O(ϵD) = (2j/d2)

+ O (ϵα/d), j = 1,...,d. (6.5.16) Similarly, for s(k) ∈ [0,1)d

(k)

with D(s(k)) &lt; ϵ, the increasing rearrangement (s(k)))∗ has components

(s(k))∗ℓ = ℓ/d(k) + O(ϵ), ℓ = 1,...,d(k). (6.5.17)

Since all the coordinate functions log |Φj| = log |φk(j)| : T → R are of bounded variation, Koksma’s inequality (see, for instance, [CDT21, § 2.5.1] for a discussion and further references) implies that for j ∈ [⌈γkd/m⌉,⌈γk+1d/m⌉),

(k))∗ℓ)| = log |φk(e2πiℓ/d

(k)

log |Φj(e2πi(s

)| + O(ϵ). Thus, by Koksma’s inequality again, we arrive at the definition of the function (6.0.8):

gφ,γ(j/d) = log φk e2πi(j− kh−=01 d(h))/d(k) + O(1/d). The increasing rearrangement notation then reads:

∗

k(j)−1 h=0 d(h) /d(k(j))

gφ∗,γ(j/d) = log φk(j) e2πi j−

+ O(1/d), (6.5.18)

j

where the index k = k(j) ∈ {0,...,l} is determined by the rule of § 6.4, which at these arguments reads: j/d ∈ [γk/m,γk+1/m).

In summary, we have proved that

(Φj(zj))∗j = gφ∗,γ(j/d) + O(ϵ) + O(1/d). Koksma’s inequality and the rearrangement inequality now yield a numerical integration estimate:

t ∈ Pϵd, t1 ≤ ··· ≤ td, z ∈ Tγd,ϵ &lt; ϵ =⇒

d

d

(6.5.19)

(2j/d)gφ∗,γ(j/d) + O(ϵd) + O(1).

2tj · log |Φj(zj)| ≤

j=1

j=1

Therefore (6.5.14) and (6.5.19) imply the following upper estimate:

 

  α

d

α d

1 d

2(j/d) · gφ∗,γ(j/d)

{log |F(Φ(z))|} ≤

+ O(ϵα) + O

sup

m

z∈Tγd,ϵ

j=1

+ o(α). (6.5.20)

23Or rather, nondecreasing.

- At this point, Koksma’s inequality applies yet again to prove the following estimate, uniformly on the well-distributed part Tγd,ϵ ⊂ Td:


1

α m ·

α d

2t · gφ∗,γ(t)dt + O(ϵα) + O

{log |F(Φ(z))|} ≤

sup

+ o(α). (6.5.21)

z∈Tγd,ϵ

0

- 6.5.22. Noise canceling. To handle the complementary (badly distributed) part of the integration torus Td, we select the “sufficiently big” exponent M of the damping Vandermondian:


supT log |Φ| c′(ϵ)

α d2

M :=

, (6.5.23)

where c(ϵ) is the function from (6.5.9), and we recall that we have assumed the condition d ≥ d0(ϵ) in that lemma. On the poorly distributed part Td ∖ Tγ,ϵd we get:

{log |W(z)F(Φ(z))|} = O(ϵα) + o(α).

sup

(6.5.24)

z∈Td∖Tγd,ϵ

Putting together (6.5.21), (6.5.24), and Lemma 6.5.3, we derive the uniform estimate

1

α m ·

log d d

2t · gφ∗,γ(t)dt + Oϵ

{log |W(z)F(Φ(z))|} ≤

sup

α + O(ϵα) + o(α). (6.5.25)

z∈T

0

- 6.5.26. The Cauchy bound. Our upper bound on the leading xn coefficient β now follows as the combination of (6.5.13) and (6.5.25)

log |β| ≤

α m·

1

0

2t · gφ∗,γ(t)dt − α log |φ′l(0)| +

α m2

l

k=1

γk2 log |φ′k(0)|

+ Oϵ

log d d

α + O(ϵα) + o(α).

(6.5.27)

This asymptotic inequality, upon taking the limits in the order α → ∞,d → ∞, and ϵ → 0, already proves the special case b = 0,e = 0 of the theorem, whereby β ∈ Z ∖ {0} is a nonzero rational integer and therefore at least one in magnitude. To complete the general case, it remains to estimate the denominator of the leading order coefficient β ∈ Q× in F(x).

- 6.6. Denominator arithmetic. This is a new aspect which we did not encounter


in [CDT21]. We consider all the possible combinations (6.2.8) with ci,k ∈ Z, and in those, we estimate prime-by-prime the worst possible denominator that may arise in a leading order monomial coefficient β, under the premises of Lemma 6.2.6 and the denominator types (6.0.9). We prove exp ατ♭(b) + o(α) as the best-possible (exact) formula in the e = 0 case. For the general case with added integrals, the exact denominator worst-case analysis seems subtle — especially if in the actual m = 14 case in § 13 of our main application one tries to consider the finer denominators we indicate by Remark 10.2.3; — but we provide a handy upper estimate which turns out to be the quantity exp ατ♭(b) + ατ♯(e) + o(α) = exp(ατ(b;e) + o(α)) of the statement of Theorem 6.0.2. We suspect our estimate to be pretty sharp in the case that we use for the proof of Theorem A.

- 6.6.1. A preview on τ♯. It is plain from the way these growth rates τ♭(b) and τ♯(e) are added up that we are separately estimating the extra denominators that the fac-


tors ne

introduce from (6.0.9). The parameter ξ ∈ [0,m] of the definition (6.0.6) of τ#(e) is used for the cutoff in Lemma 5.0.4 to decide for which primes p to estimate the added power of p in den(β) based on the lemma, and for which primes to estimate it based, instead, directly on the remark that every product fi

i

### (x1)···fi

(xd) has only a limited number of factors involving “extra n denominators” in (6.0.9): namely, precisely ( mi=1 ei)d/m of the d factors contribute, if we count with multiplicities ne

1

d

. For the primes p ≤ ξD, we use the latter trivial estimate; for the range p &gt; ξD, we estimate by Lemma 5.0.4 using that the leading ≺-order exponent vector n is, upon relabeling the variables, close to (mD/d,2mD/d,...,dmD/d).

i

This means looking respectively into the left-hand side and the right-hand side of the identity i,k ci,kxkfi

(xm) = m βmxm. In our d → ∞ asymptotic, our ≺-leading exponent vector n ≈ (mD/d,2mD/d,...,dmD/d) realizes once again the cross-variables dimension, with an integration variable t := jm/d ∈ [0,m] that leads up to the function max(ei) · Iξm(ξ) of Definition 6.0.1. More precisely, recalling that we will take ϵ → 0 in the end, which will automatically force δ → 0, the latter emerges as the 0 m+δ Riemann integral of the

### (x1)···fi

1

m

[max(1,tD − D),tD] gcd{[1,...,ξD],[max(1,tD − D),tD]}

maxi(ei) D

log

dt

estimates from Lemma 5.0.4. As this latter estimate goes “across the variables,” it only “sees” the ne

exponents through their common capping maxi(ei), based on the remark that, separately in every variable xj, all the terms [xnj ]fi(xj) have added denominators multiplying at most by nmax

i

i(ei); this has to be taken uniformly in i ∈ {1,...,m} (hence the maximum over i), as each given function species fi will occur from some product of (6.2.8) at every single coordinate xj. To leverage that many of the fi could have smaller added denominators ne

than the common nmax

i

i(ei) capping of this cross-variable denominator estimation, we use a balancing parameter ξ and directly estimate the primes p ≤ ξD from the multiplicity density ( mi=1 ei)d/m of affected factors in each product fi

### (x1)···fi

### (xd), in which an extra pe

1

m

denominator could possibly be hiding (this is a conservative estimate!).

i

We now execute both points τ♭(b) and τ#(e) of this den(β) majorization program. In these denominator estimates, the essential point is that our ≺-minimal exponent n ∈ (m + δ)D · Pϵd in F(x) has uniformly distributed components, but the corresponding information on k ∈ D ·Pϵd is now ignored. (It is conceivable that the latter could be also exploited to give a more precise bound; however, we were unable to do that in our applications at hand.)

This is the exact opposite to the archimedean growth estimate in § 6.5.

- 6.6.2. The τ♭(b) piece. Consider any of the lowest order exponent vectors


n = (n1,...,nd) ∈ (m + δ)D · Pϵd, as given by Lemma 6.2.6. Recall that in § 6.4 we relabeled the coordinates to assume — simply for a notational convenience — that our n has nondecreasing components: n1 ≤ ··· ≤ nd. Then, by Corollary 6.2.11, we have

nj ≤ (1 + ϵ)mD(j/d) + 2mϵD ≤ mD(j/d) + 3mϵD, j = 1,...,d.

(6.6.3)

We need to compute the lowest common denominator of all the nonzero rational numbers β ∈ Q× that may arise as the xn coefficient in any product

### 1 ···xk

xk

d · gπ(1)(x1)···gπ(d)(xd) ∈ Q x (6.6.4)

d

1

with some arbitrary k ∈ D · Pϵd, some arbitrary permutation π of {1,...,d}, and for each i ∈ {1,...,m}, some arbitrary formal functions

∞

xn [1,...,bi,1 · n]···[1,...,bi,r · n]

g1+(i−1)d/m(x),...,gid/m(x) ∈

Z. (6.6.5)

n=0

This means nothing more nor less than the lowest common multiple of all products

d/m

m

r

s=1

i=1

h=1

1,...,bi,h · nπ((i−1)d/m+s) , π ∈ Sd, (6.6.6)

- as π ranges over all permutations of {1,...,d}. We handle (6.6.6) with a prime-by-prime determination of the maximizing val-


uation. The following simple lemma is where the special condition (6.0.3) on the denominators shape matrix b is used, in all our theorems in §§ 6, 7.

Lemma 6.6.7. For every prime p, every vector (c1,...,cm) ∈ Nm of the form

0 = c1 = ··· = cu &lt; cu+1 = ··· = cm =: c, (6.6.8)

and every nondecreasing sequence n(1) ≤ ··· ≤ n(km) consisting of km positive integers, the following equality holds:

max

π∈Skm

valp

=valp

m

k

[1,...,ci · n(π ((i − 1)k + s))]

s=1

i=1

m

k

[1,...,ci · n((i − 1)k + s)] .

s=1

i=1

(6.6.9)

In other words, as π ∈ Skm ranges through all permutations of {1,...,km}, the identity permutation π = id maximizes the p-adic valuation in (6.6.9). Proof. The condition (6.6.8) simplifies the requisite product (6.6.9) to

m

k

[1,...,c · n(π ((i − 1)k + s))]. (6.6.10)

s=1

i=u+1

The lowest common multiple [1,...,N] of the first N positive integers has p-adic valuation equal to loglogNp , and so the quantity in (6.6.9) under maximization is exactly equal to

m

k

s=1

i=u+1

log c log p

log n(π ((i − 1)k + s)) log p

+

. (6.6.11)

From the km positive integers {n(1),...,n(km)}, we have to pick k(m − u) with pairwise distinct indices to maximize the sum (6.6.11). Clearly this is maximized

by picking the k(m − u) largest available numbers n(•), so in particular our monotonicity assumption on n(•) gives that (6.6.11) is maximized by the identity permutation π = id, with maximum

km

j=ku+1

log c log p

log n(j) log p

+

. □

Applying (6.6.3) on the nondecreasing sequence n, together with our condi-

- tion (6.0.3) on the m × r array, we find by Lemma 6.6.7 that as soon D ≫ϵ 1, all the lowest common multiple products (6.6.6) divide


d/m

m

r

s=1

i=1

h=1

1,...,bi,h · (i − 1)D + smD/d + ϵBD , (6.6.12)

where the constant B := m · maxi,h{bi,h}.

By the prime number theorem, the lowest common multiple cap (6.6.12) evaluates in the D → ∞ asymptotic to

 

 

d/m

r

m

bi,h · (i − 1)D + smD/d + O(ϵD)

exp

s=1

i=1

h=1

 mD

 

d/m

m

σi · (i − 1)/m + s/d + O(ϵdD)

= exp

(6.6.13)

s=1

i=1

m

i/m

= exp α

σi

2tdt + O(ϵα) + od→∞(α)

(i−1)/m

i=1

= exp ατ♭(b) + O(ϵα) + od→∞,ϵ→0(α) ,

recalling our definition (6.2.10) of the vanishing order parameter α = mdD/2.

- Remark 6.6.14. The statement of Lemma 6.6.7 ceases to be true if the condition (6.6.8) is relaxed to an arbitrary monotonic 0 ≤ c1 ≤ ··· ≤ cm. Thus, with τ♭(b) = m12 mi=1(2i − 1)σi as the definition in (6.0.4), the proof of the theorem would no longer hold if we relaxed the crude capping (6.0.3) of our denominator types to an arbitrary matrix b having columns with nondecreasing components. △

- Remark 6.6.15. Unlike for the archimedean growth estimate in § 6.5.15, our


computation here ignored the uniform distribution constraint k ∈ D ·Pϵd inside the trivial estimate k ∈ [0,D]d. This was how the growth rate τ♭ was defined, not to take account of the distribution of the exponents k of the auxiliary polynomials; for this definition, it is an exact computation. In contrast, it was crucial for the horizontal integration idea to exploit the uniformly distributed components of the ≺-leading x = 0 exponent n ∈ (m + δ)D · Pϵd.

In principle (or in practice), upon calculating a denominator rate still more involved than the term DenN(b,ϵ,d,ε) in Theorem 8.0.1, one could formulate a version of Theorem 6.0.2 in which τ(b;e) is formally refined to a complicated limiting formula that does also takes account of the uniform components restriction on the exponent vectors k ∈ [0,D]d in the make-up of the auxiliary function (6.2.8); and where denominator shapes still finer than our template form (7.0.1) could be

considered. The denominators in Remark 10.2.3, and similar forms involving products of binomial coefficients or products of primes from restricted intervals, are the typical example to have in mind for prospective applications; for deeper studies and more complicated examples, cf. [Vio04, RV96, Sor16, Zud14, DZ14]. In the situation of our application to our main Theorem A, we did not succeed in making any (non-negligible) use of the uniformly distributed k for handling the more restricted denominator types of Remark 10.2.3. △

- 6.6.16. The τ#(e) piece. To estimate the denominator surplus from the extra integration denominators ne, we will separately (as an upper bound) multiply the principal denominators cap (6.6.12) by the lowest common denominator of all the possible xn coefficients β ∈ Q× of all possible products


### 1 ···xk

xk

d · gπ(1)(x1)···gπ(d)(xd) ∈ Q x ,

1

d

across all possible k ∈ D · Pϵd, some arbitrary permutation π ∈ Sd, and, for each i ∈ {1,...,m}, arbitrary formal functions

∞

xn nei

g1+(i−1)d/m(x),...,gid/m(x) ∈

Z. (6.6.17)

n=0

This multiplies separate local estimations of the highest possible power of a denominator at every prime p. Consider ξ ∈ [0,m] the parameter of the definition (6.0.5). We estimate differently the cases p ≤ ξD and p &gt; ξD. Firstly we collect two basic standard facts, the first of which is a version of the prime number theorem, and the second, an immediate consequence:

- (a) The product of the primes p ≤ n is asymptotic to exp(n + o(n)).
- (b) The product of the proper prime powers pa ≤ n,a ≥ 2, is bounded by exp(O(√n) = exp(o(n)).

Together, they imply:

- (c) The lowest common multiple [1,...,n] = exp(n + o(n)).


These properties prove that for the xn coefficient denominator of the “generic” [1,...,ξD]⌊d(

m

i=1 ei)/m⌋ · xk

### 1 ···xk

d · gπ(1)(x1)···gπ(d)(xd) ∈ Q x , (6.6.18) we have:

1

d

(i) the totality of the primes p ≤ ξD add only a negligible exp(o(ξD)) =

exp(o(α)) factor to the denominators of (6.6.18); (ii) the clearing factor

[1,...,ξD]⌊d(

m

i=1 ei)/m⌋ = exp ξdD

= exp ξ

m

i=1

m

ei /m + o(α)

i=1

ei · 2α/m2 + o(α) .

It is clear then that, up to an exp(od→∞,ϵ→0(α)) factor, the lowest common denominator of all the xn coefficients of all the formal expressions (6.6.18), as the hj(x)

range over (6.6.17), n ranges over (m + δ)D · Pϵd, and k ranges over D · Pϵd, is a divisor of the lowest common denominator of all formal expressions

[1,...,ξD]∞

(n1 − k1)maxi(ei) ···(nd − kd)maxi(ei) , n ∈ (m + δ)D · Pϵd, k ∈ D · Pϵd; and that, again up to an exp(od→∞,ϵ→0(α)) factor, this is a divisor24 of

d

j=1 primes p&gt;ξD:

p divides some positive integer in [mD(j/d)−D,mD(j/d)]

pmax

i(ei). (6.6.19)

By Lemma 5.0.4, if m(j/d) &gt; 1, the inner product in (6.6.19) is asymptotic to the exponential of

 

 

⌊(m(j/d)−1)/ max(1,ξ)⌋

max

ei D

1/h

i

h=1

m(j/d) ⌊(m(j/d) + max(0,ξ − 1))/max(1,ξ)⌋

− ξ,0 + o(D).

+ max

ei D max

i

In the case m(j/d) ≤ 1, the inner product in (6.6.19) is asymptotic to the exponential of

ei D max{0,m(j/d) − ξ} + o(D).

max

i

Hence, recollecting our Definition 6.0.1 of the integrated LCM cost function Iuv(w), we find that as d → ∞, so that the discrete variable t := m(j/d) converges to the continuous Lebesgue measure of the segment [0,m], the horizontal integration computes the asymptotic full denominator product (6.6.19) to the following, up to an exp(od→∞,ϵ→0(α)) factor:

ei · Iξm(ξ) + od→∞,ϵ→0(dD)

exp (dD/m) max

i

ei · Iξm(ξ) + od→∞,ϵ→0(α) .

= exp (2α/m2) max

i

(6.6.20)

All in all, we obtain for any ξ ∈ [0,m] the upper estimate

m

exp (2α/m2) · ξ

ei · Iξm(ξ) + o(α) + od→∞,ϵ→0(α)

ei + max

1≤i≤m

i=1

(6.6.21) on the addition to the denominator from the ne factors in (6.0.9) in any leading order coefficient of our auxiliary function F(x) in Lemma 6.2.6.

Our definition of the rate exp α · τ♯(e) + o(α) is as the minimum of the total added denominators estimate (6.6.21) over the parameter ξ ∈ [0,m].

24Even upon including all k ∈ [0, D]d, that is once again ignoring the k ∈ Pϵd constraint.

- 6.7. Proof of Theorem 6.0.2. We combine the upper bound (6.5.27) on the leading xn coefficient β ∈ Q× with the added up upper estimates that we computed

- in § 6.6.2 and § 6.6.16 on the denominator den(β) ∈ N&gt;0 of that coefficient. The latter give:


log |β| ≥ −α · τ♭(b) + τ♯(e) + od→∞,ϵ→0(α). (6.7.1) The former simplifies to:

log |β| ≤

α m·

1

0

2t · gφ∗,γ(t)dt − α log |φ′l(0)|

+

α m2

l

k=1

γk2 log |φ′k(0)|

|φ′

k−1(0)|

+ od→∞,ϵ→0(α).

(6.7.2)

The combination of (6.7.1) and (6.7.2) sifts out in the α → ∞,d → ∞,ϵ → 0 limit to

m ≤

1 0 2t · gφ∗,γ(t)dt + m1 lk=1 γk2 log |φ

′ k(0)|

|φ′k−1(0)| log |φ′

l(0)| − τ♭(b) − τ♯(e)

, (6.7.3) which is precisely our claimed holonomy bound. □ At this point, a reader primarily interested in the proof of Theorems A and C

can skip directly ahead to § 9 on a first reading.

- 6.8. Completion of the proof of Theorem 2.8.4. In § 2.11, by a direct application of Theorem 2.5.1, we already proved the property (∗) in Theorem 2.8.4 towards the arithmetic characterization of the log2(1 − x) function. This was the case — the one of relevance to the sample application to Q-linear independence proofs that we gave in § 2.11.12 — that the minimal order differential operator L has an essential singularity at the “fourth puncture” x = δ from the statement of the theorem. With the feature of the multiple maps φ in Theorem 6.0.2, we can now complete the proof of the full Theorem 2.8.4 by handling the case that x = δ is at most an apparent singularity of L.


Proof of Theorem 2.8.4. From the discussion in § 2.11, as the setup of the theoremunder-proof implies that our type [1,...,n][1,...,n/2] formal function f(x) ∈ Q x has a meromorphic pullback under φ(z) := 8(z+z

3)

(1+z)4 , where already |φ′(0)| = 8 &gt; τ = 3/2, we certainly get the existence of a minimal-order nonzero linear differential operator L over Q(x) satisfying L(f) = 0. It remained to cover the case that the linear ODE L(F) = 0 has a full set of meromorphic solutions in a neighborhood of x = δ. Upon multiplying by a nonzero polynomial Q ∈ C[x]∖{0} to clear up the possible meromorphic poles, this is equivalent to the assumption that the holomorphic function germ Q(x)f(x) ∈ C x is analytically continuable as a holomorphic function along all paths in P1 ∖ {0,1,∞}. By Proposition 2.9.3, this condition in turn furnishes a meromorphic pullback φ∗f = (φ∗(Qf))/φ∗Q ∈ M(D) under all holomorphic mappings φ : D → C ∖ {1} subject to φ−1(0) = {0}.

The reason that the previous argument breaks down in this case is that, in the absence of the fourth singularity δ ∈/ {0,1,2,∞}, there is no longer a reason for the Q(x)-linear independence of f (x/(x − 1)) from the four other functions in (2.11.10), and we only have m = 4 with the functions

f1(x) := 1, f2(x) := log(1 − x), f3(x) := log2(1 − x), f4(x) := f(x), (6.8.1)

and the choice of denominators type given by 12b0 and e = 0 of Example 6.0.20. On the other hand, the absence of δ spares us the trouble to have the analytic

mapping φ to necessarily cover the value δ only once, and we can take a completely arbitrary φ : D → C ∖ {1} subject only to φ−1(0) = {0}.

Suppose for the contradiction that there exists a fourth Q(x)-linearly independent function f(x) in (6.8.1) still of the type [1,...,n/2][1,...,n], and therefore completing the combined type 21b0 from Example 6.0.20. With S = T = ∅ and H taken as the four-dimensional Q(x)-linear span of (6.8.1), we use the symmetrization dictionary φY (2) ⇝ φY

0(2) described in Basic Remark 9.0.20 in the section § 9 on the y := x + x/(x − 1) = x2/(x − 1) descent, with technical details given by Lemma 9.0.3 (on the algebraic and arithmetic sides) and Lemma 9.0.13 (on the analytic side). Explicitly, using the involution w(x) := x/(x − 1) and the symmetrization coordinate y := x + w(x) = xw(x) = x2/(x − 1), we have for Hw=1 the four-dimensional Q(y)-vector space of the denominator type denoted b0 in Example 6.0.20, with e = 0 (no added integrations), and spanned by 1, y(4 − y) arcsin

√y

√y 2

2

, and the symmetrizations of f(x). In the notation of Basic Remark 9.0.20, where in particular h = λ2/(λ−1) = −256q +··· denotes a hauptmodul (9.0.1) of Y0(2) written out in the coordinate q := e2πiτ, we select for our ambiance the analytic mapping

2 , arcsin

0(2) := h ◦ Gob(1/2,10,3) ∈ O(D), (6.8.2)

φY

where Gob(1/2,10,3) : D → D is the domain described in § A.2. Lemma A.2.2 computes |Gob′(1/2,10,3)(0)| = 198/505 for the conformal radius of this domain, giving

198 505

|φ′Y

0(2)(0)| = 256 ·

= exp(4.608886...) (6.8.3)

for the conformal size of our ambient analytic map. It is usefully large in comparison to the denominators growth rate τ(b0) = 21/8 = 2.625 from Example 6.0.20.

Here Corollary 9.0.19, as interpreted by Basic Remark 9.0.20 and once again using a suitable polynomial multiplier Q ∈ C[y] ∖ {0} to clear all the possible meromorphic poles, proves that our choice (6.8.2) resolves analytically the fourdimensional holonomic Q(y)-module Hw=1:

dimQ(y) Hw=1 = 4, φ∗Y

0(2)Hw=1 ⊂ M(D). (6.8.4)

This is all conditional on the supposed falsity of the theorem under proof. It is to this Q(y) situation that we apply Theorem 6.0.2, with m := 4 and the following choices of the intermediate maps φk and division parameters γk:

l := 2;γ1 := 3/5,γ2 := 2;

- φ0(z) := φY

0(2) e−5z ,

- φ1(z) := φY

0(2) e−1/2z ,

- φ2(z) := φY


0(2)(z).

(6.8.5)

Mathematica then yields a holonomy quotient (6.0.10) of slightly under &lt; 3.9, which is the desired contradiction to complete the proof of the Q(x)-linear independence of the four original functions (6.8.1).

Finally, the integral refinement over Q x, x1, 1−1x follows at this point from the Hermite–Lindemann–Weierstrass and Mahler theorems in transcendence, exactly as in the proof of Theorem 2.7.2; and then the upgrade from Q x, x1, 1−1x

to Q x, 1−1x follows from our strict [1,...,n][1,...,n/2] denominators requirement exactly as in point (ii) in the proof of Theorem 2.7.2. □

Example 6.8.6. With m = 3 and the true functions

√y 2

√y 2

1, y(4 − y) arcsin

, arcsin

2

now using the type

 

 , e = (0,0,0), τ(b;e) =

0 0

7 3

- 0 2
- 1 2


b =

,

a short numerical experimentation, which we have not attempted to make rigorous, suggests that for l = 2 (two division points) and maps of the form

0(2) (γkz), k = 0,1,2, the minimizing holonomy bound on the three functions should probably be attained

φY

0(2)(z) := h(Gob(r,e,f)(δz)), φk(z) := φY

- at (for example) about the choice (r,e,f) ≈ (0.55,∞,5); (γ1,γ2) ≈ (0.19,0.65), (r0,r1) ≈ e−4.3,e−0.76 , δ ≈ 0.77,


with holonomy quotient value (6.0.10) being at ≈ 3.239. △

7. Convexity in Bost’s slopes method

We begin with the following clean refinement of Theorem 2.5.1, which finally we prove in this section by a single variable method based on [BC22, § 5]. This simple result by itself suffices for our application to Theorems A and C, although (in the case of the former) only by the narrowest of margins. The tenor of this section, whose main results are stated in § 7.1 after a short introduction, is what we are calling the convexity input that leads up to sharpened holonomy bounds. The improvements are usually fairly small, but they are significant enough to comfortably pass the numerical margin in the requisite numeric in the proof of Theorem A, and thereby make fully convincing the Arakelov theory path to the irrationality proof of L(2,χ−3).

- Theorem 7.0.1. With the same standing assumptions of Theorem 6.0.2, consider a holomorphic mapping φ : (D,0) → (C,0) with derivative (conformal size) satisfying the condition


log |φ′(0)| &gt; max{σm,τ(b;e)}. (7.0.2)

Suppose there exists an m-tuple f1,...,fm ∈ Q x of Q(x)-linearly independent formal functions with denominator types of the form

∞

xn nei[1,...,bi,1 · n]···[1,...,bi,r · n]

, ai,n ∈ Z,

fi(x) = ai,0 +

ai,n

n=1

such that fi(φ(z)) ∈ C z is the germ of a meromorphic function on |z| &lt; 1 for all i = 1,...,m. Then

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − τ(b;e)

m ≤ T2

. (7.0.3) In particular, the formal functions f1,...,fm are holonomic.

If moreover all functions fi are a priori assumed to be holonomic, the condi-

- tion (7.0.2) can be relaxed to |φ′(0)| &gt; eτ(b;e).


When e = 0, then (as previously noted after the statement of Theorem 6.0.2) τ(b;e) coincides with the τ(b) of Theorem 2.5.1. Hence Theorem 2.5.1 is an immediate corollary of Theorem 7.0.1.

As discussed in § 2.1, the b = 0, e = 0 case of Z x functions was established by Bost and Charles [BC22, Corollary 8.3.5]. Charles explained to us that their method can be modified to take denominators into account and obtain the following weaker form25 of (7.0.3) for a starting bound:

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − (σm + max1≤i≤m ei)

m ≤ T2

. (7.0.4)

The basic idea of Theorem 7.0.1 is to use the same archimedean estimate as in [BC22], but incorporate into it a closer nonarchimedean evaluation height counterpart that, sufficiently for our purposes in the paper, improves the denominator of the initial bound (7.0.4). Remarkably, despite two seemingly rather different methods being used (the concentration of measure method exploiting multivariable approximations in § 6, and a single variable evaluation heights scheme in the present section), the final denominator term is exactly the same in both Theorems 6.0.2 and all the results in the present section. The measure concentration method is nevertheless theoretically more precise in the general denominators aspect, even though no difference is made to any case of relevance to this paper. In the next section § 8, we formulate the most precise of our holonomy bounds by blending together the measure concentration feature of § 6 with the Bost–Charles feature of the present § 7.

For the present section and the next, we use Bost’s slopes inequality in Arakelov theory. A practically equivalent framework would be the elementary dynamic box principle of § B; we stick to the former choice for variety in our paper, and because the archimedean evaluation height estimate requires in any event the appeal to some relatively deep theorems in Arakelov theory. We hope that the elementary evaluation heights arrangement in § B could nevertheless be helpful to some readers as an introduction to the tenor of the more elaborate method (due to Bost) that we take up here.

We also note that one can more intrinsically formulate the proof of (7.0.3) in

terms of Bost’s theta invariants h0θ and h1θ as in [Bos20, BC22]. The latter pursue the concept of absolute dimension for the “space of global sections” of a (countably)

infinite-dimensional Hermitian vector bundle over an arithmetic curve, under the traditional analogy between number fields and algebraic curves over finite ground fields. We do not pursue this approach here as the subsequent “convexity improvements” of the archimedean growth term in (7.0.3) seem to be more of an analytic than a geometric nature.

25Conditional, as always, on the positivity of the denominator.

- 7.1. Improvements from convexity. In § B.3, the dynamic pigeonholing involves a certain upper bound (B.3.2) on the interval of possibilities for each Tay-


lor coefficient of a power series F(x) = mi=1 Qi(x)fi(x) ∈ Q x in the range of the auxiliary evaluation map, given all previous coefficients of that power series.

This upper bound is the result of estimating a Cauchy contour integrand (B.3.1) over T to express the zn coefficient of the x = φ(z) pullback of an element of

ψD ED(n) ⊂ xn · Q x . As in Theorem 6.0.2, there is no particular reason to stick to a single fixed analytic map φ for each filtration layer n in this set of analytic estimates. Notably, depending on n/D, the ambient map φ, and the choice of Euclidean metric structure in the evaluation module ED (cf. § 7.2 below), there is a certain optimal choice of an intermediate radius r = r(n) ∈ (0,1] for estimating this n-th archimedean evaluation height analytically via the pullback by x = φ(r(n)z); the only difference is that now, in the single-variable analysis, the integration procedure over n/D is “vertical” along the vanishing order, rather than “horizontal” across variables. The choice of r(n) has a geometric significance with convex hulls; incidentally giving another nuance to the name slopes method. It aligns with the well-known fact that the Nevanlinna growth characteristic, and various cognate quantities, are convex increasing functions of the logarithm of the radius.

In this section, we compute these optimal choices r(n) for two types of Euclidean metrics in the evaluation module: the Bost–Charles metric from [BC22], and an explicit family of binomial metric weights λtr +µt depending on three real parameters (r,λ,µ), which are better amenable to numerical computation and still tend in practice to return close-to-optimal bounds for the best triple (r,λ,µ). With either of these variations, the results of this section alone (which are independent of § 4 and § 6, see also § 1.3) lead to a proof of Theorems A and C. We spell them out

- in § 7.1.1 and § 7.1.12 next, and prove them in § 7.4 and § 7.5 after preparations in § 7.2. Along the way, the proof of the more basic Theorem 7.0.1 appears in § 7.3. After that, in § 7.6, we discuss a further improvement that lines up with — and theoretically26 strengthens — Theorem 6.0.2 of the previous section.


- 7.1.1. The Bost–Charles characteristic. Inspired by [BC22, § 5], we introduce a (doubled) Nevanlinna-type growth characteristic, sticking for simplicity to the case of relevance here of holomorphic (rather than meromorphic) disc maps D → C. Crucially for this approach, there turns out to be an interpretation of this growth characteristic as an arithmetic intersection number in the Bost–Charles theory.


- Definition 7.1.2. For a nonconstant holomorphic27 mapping φ : D → C, define the Bost–Charles characteristic function


T(·,φ) : (0,1] → R, T(r,φ) :=

log |φ(z) − φ(rw)|µHaar(z)µHaar(w).

T2

(7.1.3) As with the usual Nevanlinna and Ahlfors–Shimizu characteristics, see [Nev70,

§ 3.3.5] or [BG06, Remark 13.3.8], we have:

- Lemma 7.1.4. The Bost–Charles characteristic T is a convex increasing function of log r.


26At least in all the cases that we encountered in practice; see Remark ?? 27In the general meromorphic case, which we will not consider here, a suitable polar counting

term would have to be added.

Proof. The Poisson–Jensen formula allows the following rewriting of the double continuous integral T(r,φ) as a single continuous integral of a discrete sum:

 

 

r u

log+

log |φ(z)| +

T(r,φ) =

µHaar(z). (7.1.5)





T

u∈D φ(u)=φ(z)

We have substituted here u := rw. The lemma now follows upon remarking that the finite sum in the curly brackets is itself a convex increasing function of log r for each given z ∈ T. □

We give two essentially equivalent formulations for the main theorem of this section.

- Theorem 7.1.6. Assume the same conditions and notation as in Theorem 7.0.1. Let


1 = rl &gt; rl−1 &gt; ··· &gt; r0 &gt; 0 be a sequence of subradii, and consider the slopes

T(rk,φ) − T(rk−1,φ) log rk − log rk−1

. (7.1.7)

αk :=

Assume that αl ∈ [0,m]. Then we have the following improvement over the bound (7.0.3):

( T(rk,φ)− T(rk−1,φ))2 log rk−log rk−1

log |φ(z) − φ(w)|µHaar(z)µHaar(w) − m1 lk=1

2

m ≤ T

. (7.1.8)

log |φ′(0)| − τ(b;e)

By Lemma 7.1.4, the bound of Theorem 7.1.6 is only improved if one refines the sequence of subradii, subject to the inequality αl ≤ m on the slopes. Thus, in the limit, we obtain a continuous version of this theorem (see Theorem 7.1.10 below). In our experience, the extra numerical saving obtained in the limit is negligible once one chooses just a few division points. Moreover, it seems more practical from a computational standpoint to compute bounds on specific values of T(r,φ) rather than integrals in terms of this function.

In order to formulate the continuous version of Theorem 7.1.6, we firstly introduce the following positive increasing function28 of r ∈ (0,1]:

d dr

A(r,φ) := r

T(r,φ), (7.1.9) whose notation mirrors the traditional covering spherical area function

|φ′|2 (1 + |φ|)2

1 π D(0,r)

◦

A(r,φ) :=

dxdy =

of the Ahlfors–Shimizu theory.

φ∗ωFS =: r

D(0,r)

d dr

◦

T(r,φ)

28This is, in fact, a continuous function. We will not use this, and we do not give a proof of the C1 property of T(r, φ). For the abstract purpose (not used elsewhere in our paper, neither) of making an almost everywhere sense of the d/dr derivative in (7.1.9) and the r ∈ [0, 1] Riemann integral in (7.1.11), it suffices to appeal to Lebesgue’s theorem that a monotone function [0, 1] → R is differentiable almost everywhere.

Now by interpreting the numerator of equation (7.1.8) as a Riemann sum, in the limit (under the assumption A(r,φ) ≤ A(1,φ) ≤ m for r ≤ 1) we obtain the following:

Theorem 7.1.10. Assume the same conditions and notation as in Theorem 7.0.1. Assume that A(1,φ) ≤ m. Then

log |φ(z) − φ(w)|µHaar(z)µHaar(w) − m1 0 1 A(r,φ)2 drr log |φ′(0)| − τ(b;e)

m ≤ T2

(7.1.11)

log |φ|µHaar + 0 1 A(r,φ) drr − m1 0 1 A(r,φ)2 drr log |φ′(0)| − τ(b;e)

= T

.

A further improvement is given in Theorem 7.6.4 by using a (heuristically speaking) optimal choice of the Euclidean metric in the evaluation module ED.

- 7.1.12. Binomial metrics. As in Theorem 6.0.2, the set of analytic maps φn used to estimate the nth archimedean evaluation height does not need to be of the particular form φn(z) = φ(r(n)z). We include here one more elementary and fully explicit bound using l + 1 = 2 knots with φ0(z) = Rz and φ1(z) = φ(z), but — unlike with § 7.1.1 — taking a family of metrics independent of the map φ. On the space of real auxiliary polynomials ED ⊗Z R = R[x]&lt;D, the metric can be described


as diagonalizing the monomials basis xk Dk=0−1 and giving the weights ∥xk∥ := exp(λD(k/D)r + µk). The bound works out to the following explicit form, in

which the triple of binomial metric weights {r,λ,µ} is to be optimized. Unlike for all our other holonomy bounds in this section § 7 and the next § 8, the proof of this theorem does not require any of the results from [BC22].

- Theorem 7.1.13. Assumptions and notation as in Theorem 7.0.1. We further assume that f1,...,fm ∈ Q x are all convergent on the complex disc |x| &lt; R. For r ∈ R&gt;1,λ ∈ R&gt;0,µ ∈ R, set


max{0,x − µ} r/(r−1)

(rrλ)1/(r−1) ,max{(r − 1)λ,x − λ − µ} , T(φ;r,λ,µ) :=

Γ(x;r,λ,µ) := min (r − 1)

Γ(log |φ(z)|;r,λ,µ)µHaar(z),

T

λ r + 1

µ 2

Tr,λ,µ(φ) :=

+

+ T(φ;r,λ,µ),

1/(r−1)

max{0,log R − µ} λr

χ0 := min 1,

.

Suppose that µ ≤ log R &lt; log |φ′(0)| and

T(φ;r,λ,µ) − Γ(log R;r,λ,µ)

log |φ′(0)| − log R ≤ m, χ0 &lt; 1. Then

χ0 ≤ χ1 :=

′(0)| R + χ0Γ(log R;r,λ,µ) − χ20(log R − µ) 2 1 − r(r1+1)

2Tr,λ,µ(φ) − m2 12χ21 log |φ

m ≤

. (7.1.14)

log |φ′(0)| − τ(b;e)

The extra assumption in this theorem concerning the inequalities among log R, µ, log |φ′(0)|, m, χ1, χ0 can be bypassed in the proof that follows to get, on a caseby-case basis, some bound on m in every case. We pick these particular conditions as they are satisfied in our applications. See Example 7.5.9.

The function Γ(x;r,λ,µ) emerges as the Legendre transform [Ell06, § VI] of the binomial metric weight function λtr + µt. This basic explicit computation is the content of our next lemma.

- Lemma 7.1.15. For arbitrary r ∈ R&gt;1,λ ∈ R&gt;0,µ ∈ R, and x ∈ R, we have


{tx − λtr − µt} = Γ(x;r,λ,µ). Therefore,

max

0≤t≤1

{tlog |φ(z)| − λtr − µt} µHaar(z).

T(φ;r,λ,µ) =

max

0≤t≤1

T

Proof. The proof is a direct computation. Set F(t) := xt−λtr −µt, regarding x,λ, and µ as fixed. Then F′(t) = x − rλtr−1 − µ, and so F admits a critical point in t ∈ R≥0 if and only if x − µ ≥ 0, in which case the unique such critical point is

1/(r−1)

x − µ rλ

. Therefore

t0 :=

 

- F(0) = 0 if x − µ ≤ 0

F(t0) = (r − 1)(x−µ)

r/(r−1) (rrλ)1/(r−1)

if 0 ≤ x − µ ≤ λr

- F(1) = x − λ − µ if x − µ ≥ λr


max

F(t) =

.



0≤t≤1

This is why we defined Γ(x;r,λ,µ) the way we did in the statement of Theorem 7.1.13. □

- 7.2. A brief review of Bost’s slopes method. We review Bost’s slopes method and related background material from Arakelov theory. The main references are [Bos01, §§4.1, 4.2] and [Bos20, Chapter 1]. For simplicity, we only recall the theory over Q as that is sufficient for our applications. Everything in this section holds verbatim for any number field, see [CDT24] and Remark 8.2.42.


- 7.2.1. Hermitian vector bundles on SpecZ.


- Definition 7.2.2. A Euclidean lattice is a pair E = (E,∥·∥) made of a finite rank free Z-module E and a Euclidean norm ∥ · ∥ on the vector space ER. In other words: ∥ · ∥2 is a positive definite quadratic form on ER := E ⊗Z R.


In Arakelov geometry, this coincides with the notion of a Hermitian vector bundle on SpecZ. We thus use the notion of the arithmetic degree defined as the negative of the logarithm of the covolume of the Euclidean lattice:

1 2

log det ⟨ei,ej⟩ ri,j=1 . (7.2.3) Here, r := rankE,

deg E := −log covol(E,∥ · ∥) = −

- 1

- 2∥e + f∥2 − ∥e∥2 − ∥f∥2


⟨e,f⟩ :=

is the associated inner product giving the quadratic form ∥e∥ = ⟨e,e⟩, and e1,...,er is any Z-module basis of E.

Let MQ denote the equivalence classes (places) of absolute values Q → [0,∞). At the place v ∈ MQ, we select the representative absolute value | · |v with the usual normalizations: | · |∞ is the usual absolute value for the archimedean place ∞ ∈ MQ, and |p|p = 1/p for the p-adic place p ∈ MQ. Thus v∈M

|x|v = 1 for

Q

all x ∈ Q×. Let MQfin := MQ ∖ {∞} denote the set of all finite places of Q, which is identified with the set of rational primes.

Along with the quadratic form ∥·∥ on ER, it is convenient to consider the p-adic norms ∥ · ∥p defined on EQ

by

p

r

|ci|p.

:= max

ciei

1≤i≤r

p

i=1

Note that ∥ · ∥p is independent of the choice of the basis e1,...,er of E: more intrinsically, we have pZ for the value group of ∥ · ∥p, with ∥w∥p = p−n if and only if w ∈ E ⊗Z pnZp and w ∈/ E ⊗Z pn+1Zp. Thus the Euclidean structure combines with the integral lattice structure E of the Q-vector space EQ := E ⊗Z Q to define an adelic metric (EQ,(∥·∥v)v∈M

). Conversely, we can recover the lattice E ⊂ EQ ⊂ ER as the w ∈ EQ defined by the simultaneous conditions ∥w∥p ≤ 1 for all primes p.

Q

In these notations, the arithmetic degree formula (7.2.3) takes the following adelic form:

r

- 1

- 2


log det ⟨vi,vj⟩ ri,j=1 −

deg E = −

log ∥vi∥p,

i=1

p∈MQfin

where {v1,...,vr} is any Q-basis of EQ.

Given two Euclidean lattices E,F, let E ⊕ F denote E ⊕ F equipped with the norm given by the orthogonal direct sum of the norms on the subspaces ER and FR. By definition, we have

deg (E ⊕ F) = deg (E) + deg (F). (7.2.4)

- 7.2.5. Slopes of Euclidean lattices and heights of morphisms.


Definition 7.2.6. The slope µ(E) of a Euclidean lattice E = (E,∥ · ∥) is defined as

deg E

rankE ∈ R. The maximal slope of E is defined as

µ(E) :=

µmax(E) := sup

µ(F),

0⊊F⊆E

where F runs through all nonzero Z-submodules of E and F denotes the induced Euclidean lattice of F equipped with the quadratic form obtained from restricting ∥ · ∥ to FR.

The following lemma follows from the definition.

- Lemma 7.2.7. Let E,F be two Euclidean lattices. Let E ⊗ F denote E ⊗Z F equipped with the tensor norm. Then we have


µ(E ⊗ F) = µ(E) + µ(F). Proof. See, for instance, [Che09, Lemma 2.3], which we briefly summarize here. By definition of the arithmetic degree, we have deg (E) = deg (∧rankEE), and for any two rank 1 Euclidean lattices L1,L2, we have deg (L1 ⊗ L2) = deg (L1) + deg (L2). Note that

∧rankE⊗F(E ⊗ F) ∼= (∧rankEE)⊗rankF ⊗ (∧rankFF)⊗rankE. Thus

deg (E ⊗ F) = (rankF) deg (E) + (rankE) deg (F), completing the proof of the lemma. □

Consider two Euclidean lattices E = (E,∥·∥E) and F = (F,∥·∥F) and an injective homomorphism ψ : EQ → FQ. If ψ sends the Euclidean lattice E isometrically into a sublattice of F, then µ(E) ≤ µmax(F) by the definition of the maximal slope. In general, the slope of the source lattice E can be upper-estimated in terms of the maximal slope of the range lattice F and the height of the homomorphism ψ.

Definition 7.2.8. The local v-adic height (at a place v ∈ MQ) of the monomorphism ψ is defined as the logarithm of the norm of the induced monomorphism

,∥ · ∥F,v of normed Qv-vector spaces:

### ,∥ · ∥E,v → FQ

EQ

v

v

log ∥ψ(e)∥F,v ∥e∥E,v

log ∥ψ(e)∥F,v ∥e∥E,v

hv(ψ) := sup

= sup

.

e∈EQv∖{0}

e∈E∖{0}

The global height of ψ is the sum of the local v-adic heights over all places v ∈ MQ: h(ψ) :=

hv(ψ).

v∈MQ

The tautological inequality µ(E) ≤ µmax(F) for the isometric injections E → F then generalizes to arbitrary monomorphisms ψ : EQ → FQ, in the following way.

- Lemma 7.2.9 ([Bos01], Prop. 4.5). For every monomorphism ψ : EQ → FQ


of the induced Q-vector spaces of the Euclidean lattices E and F, we have µ(E) ≤ µmax(F) + h(ψ). (7.2.10)

- 7.2.11. Bost’s slopes inequality. For filtered Euclidean lattices, the slopes inequality (7.2.10) generalizes as follows. Let F be a free Z-module, which we no longer require to be of finite rank. We suppose that there is a filtration on FQ


FQ• : FQ = FQ(0) ⊇ FQ(1) ⊇ FQ(2) ⊇ ···

with finite-dimensional graded quotients Grn(FQ• ) := FQ(n)/FQ(n+1) and such that ∩∞n=0FQ(i) = {0}.

We consider E,ψ as in § 7.2.5. In particular, the linear monomorphism ψ : EQ → FQ induces a filtration on E:

E• : E = E(0) ⊇ E(1) ⊇ ··· , where E(n) = E ∩ ψ−1(FQ(n)). Note that since E is a finite rank free Z-module and ψ is injective, we have that Grn(E•) are finite rank free Z-modules and the above filtration stabilizes to {0} after finitely many steps. Moreover, the restriction of ∥ · ∥E to E(n) gives E(n) a Euclidean lattice structure and the corresponding quotient metric on E(n)/E(n+1) equipped it with a Euclidean lattice structure E(n)/E(n+1).

We also assume that each graded quotient piece Grn(FQ• ) is endowed with a

Euclidean lattice structure. More precisely, for each n, we have a Euclidean lattice G(n) = G(n),∥ · ∥G(n) ,

where G(n) ⊂ Grn(FQ(n)) a Z-submodule such that G(Qn) = Grn(FQ(n)). The map ψ induces a linear monomorphism between the graded quotients:

ψD(n) : Grn(E•)Q → Grn(FQ• ) (7.2.12)

and its height h(ψD(n)) is defined using the above-mentioned Euclidean lattices structures E(n)/E(n+1) and G(n).

- Lemma 7.2.13 ([Bos01], Prop. 4.6). In this situation,


deg (E) ≤

∞

rank(E(n)/E(n+1)) µmax(G(n)) + h(ψD(n)) . (7.2.14)

n=0

Note that the above sum is a finite sum since E(N) = 0 for N ≫ 1.

- 7.3. The Bost–Charles bound. We follow [Bos20, BC22] with a slight modification to take denominators into account.


We recall the setting of their work for our application. Consider X = P1Z and the line bundle L := O(1) on X. We denote by x := X1/X0 the coordinate of (an affine line in) P1Z = ProjZ[X0,X1], and then for D ∈ Z&gt;0 we follow the usual identifications L = O([0]) (here [0] denotes the divisor of the point x = 0) and Z[1/x]≤D = Γ(X,L⊗D).

- 7.3.1. The Bost–Charles metric. Following the ideas in [BC22, §§8.2, 8.3], using


φ : (D,0) → (P1(C),0), we endow L = O(1) with the Hermitian metric ∥ · ∥L defined by

  =

 −

1 |z|

log+

∥1(y)∥L := exp

|z|,

z∈φ−1(y)

z∈D, φ(z)=y

where 1 = 1[0] is the canonical section (“constant function”) of L = O([0]) corresponding to the divisor [0], and y ∈ P1(C). This Hermitian metric has Cb∆ regularity in the sense of Bost–Charles (see [BC22, §§4.1.1, 4.2.1.2]). We shall de-

note this Hermitian line bundle by O(1), or by O(1)φ if we wish to indicate the dependence on φ. We work in the framework of arithmetic intersection theory using such Hermitian line bundles and Arakelov divisors with Cb∆ regularity in the sense of Bost–Charles [BC22, §4.5].

Remark 7.3.2. In [BC22], the Hermitian metric of § 7.3.1 is given by the Arakelov divisor ([0],φ∗ log+ |z|−1) . More precisely, in the sense of [BC22, §6.2.1 using Example 4.3.1], we have the compactly supported Arakelov divisor ([0],log+ |z|−1) on the smooth formal-analytic (hereafter, f.-a.) arithmetic surface

V(φ) := (Spf Z x ,(D,0),iφ) over Z, where x  → φ defines an isomorphism C x −→ ≃ C z (here z denotes the coordinate on D, and we use the assumption that φ′(0) ̸= 0), and thus its compositional inverse induces an isomorphism iφ : Spf C x ∼= D0. See [Bos20, §10.6.1] or [BC22, §6.1.1] for the general definition of smooth f.-a. arithmetic surface over a number field, and § 6.4.1.1 in loc. cit. for this construction V(φ), which also comes with a distinguished nonconstant regular function (ι,φ) : V(φ) → A1Z on the f.-a. arithmetic surface; cf [BC22, §7.1.1.1]. Here, ι : Spf Z x → SpecZ[x] = A1Z is the natural formal immersion. In the setting of [BC22, §7.2.1], the Arakelov divisor ([0],φ∗(log+ |z|−1)) is the direct image of ([0],log+ |z|−1) by the morphism (ι,φ) : V(φ) → A1Z, where the pushforward map φ∗ on Green functions is defined in [BC22, §3.4.2.1]. By [BC22, Corollary 4.4.2(ii)], this pushforward map preserves Cb∆ regularity of Green functions, which is essential for having a well-behaved arithmetic intersection theory. The explicit formula of the Hermitian metric associated to φ∗(log+ |z|−1) is given in [BC22, §5.1.2]. △

- 7.3.3. Direct images and arithmetic Hilbert–Samuel. Fix a smooth probability mea-


√

−1 2π

dz∧dz¯

sure ν on P1(C), for instance the Fubini–Study form ωFS =

(1+|z|2)2 ; the choice of ν is immaterial to the proof. As in [BC22, § 6], the Hermitian metric on L combines with fiberwise integration over the manifold X(C) to define a Euclidean lattice structure on the Z-module Γ(X,L⊗D). Explicitly, we norm s ∈ Γ(X,L⊗D) by

∥s∥2L ν.

∥s∥ :=

X(C)

Following [BC22, § 6.1.2.2], we denote by ΓL2 X,ν;L⊗D this Euclidean lattice. Up to the integration metric weight ν, in a D → ∞ asymptotic sense, this is essentially the zeroth direct image of L = O(1)φ under the structure morphism V(φ) → SpecZ. As in [BC22, §8, Theorem 8.2.5], we can express the arithmetic Hilbert–Samuel formula on the arithmetic surface X = P1Z into the form

- 1

- 2


deg ΓL2 X,ν;L⊗D =

(L · L)D2 + o(D2). (7.3.4)

When the Hermitian metric in L = O(1) is smooth, this formula is due to Zhang [Zha95, Theorem 1.4] with an additional input by Bost in comparing two Hermitian metrics in the proof of [Bos20, Theorem 10.3.2]. Zhang’s theorem is a refinement to (non-pointwise-strict) semipositive curvature (Chern form) c1(L,∥ · ∥) ≥ 0 of the work of Gillet–Soul´e [GS92] and Bismut–Vasserot [BV89]; see also Abbes– Bouche [AB95] for an outline of a more direct approach. Following the idea in [Bos99, §5] and [BC22, §§3–4] to separate the Green function into a smooth Green function and a Cb∆ function, the same arithmetic Hilbert–Samuel formula holds for ample line bundles with Cb∆ Hermitian metrics of pointwise non-negative Chern form (as defined in [BC22, § 4.2.1.2]), and so the formula is also valid in our setting.

In terms of φ, Bost and Charles [BC22, Theorem 5.4.1 and Proposition 5.4.2] provide the following formula for the self-intersection number:

(L · L) = O(1)φ · O(1)φ =

log |φ(z) − φ(w)|µHaar(z)µHaar(w) = T(1,φ).

T2

(7.3.5) We will review their computation in our mild generalization in Lemma 7.4.5

further down.

Proof of Theorem 7.0.1. Note that the choice of b is not unique; we may permute the columns of b without changing the form of the fi. Therefore, after a suitable permutation of the columns, we may assume u1 ≤ u2 ≤ ... ≤ ur. We keep this convention for all the proofs in § 7.

For D ∈ N, we take for our evaluation module the following free Z-module of rank m(D + 1):

uh+1

r

[1,...,ξD]e

i

fi · Z[1/x]≤D, (7.3.6)

ED :=

[1,...,yh+1D]···[1,...,yrD]

i=uh+1

h=0

where u0 := 0,ur+1 := m, ξ ∈ [0,m] and yh ∈ [0,bhm] ⊂ R are auxiliary parameters to be optimized in the proof. Note that the indexing of ED in equation (7.3.6) differs slightly from the notation of § 2.13.1; the difference amounts to considering polynomials of degree &lt; D rather than ≤ D. We use this normalization — which asymptotically makes no difference and so is ultimately an aesthetic choice — so that we can talk below about sections of L⊗D rather than L⊗(D−1).

To endow ED with a Euclidean norm, we take the orthogonal direct sum (7.3.6) of the lattices

[1,...,ξD]e

i

Z[1/x]≤D ⊂ Γ X,L⊗D R ,

[1,...,yh+1D]···[1,...,yrD]

with each of these summands inheriting the norm induced from O(1)φ = L. We shall denote this Euclidean lattice by ED.

By (7.3.4) and (7.3.5), we have

deg ED =

=

r

m

m 2 O(1)φ.O(1)φ +

ei D2 + o(D2)

uhyh − ξ

i=1

h=1

r

m

m 2

ei D2 + o(D2).

uhyh − ξ

T(1,φ) +

i=1

h=1

(7.3.7)

Let X denote XQ = P1Q. We identify Spf Q x = X0 as the formal completion of X at its closed subscheme 0. This designates fi(x) ∈ Γ( X0,O X

), for i = 1,...,m. Let Γ( X0,L⊗D) denote the global sections of L⊗D| X

0

; these get identified with

0

Γ( X0,L⊗D) = x−DQ x =: FQ. (Here, x−DQ x denotes the Q-vector space generated by xk, where k ≥ −D.) Thus fiΓ(X,L⊗D) ⊂ Γ( X0,L⊗D), and we have the evaluation map

m

ψD : ED ⊗Z Q → FQ, (Qi)1≤i≤m  →

fiQi, (7.3.8)

i=1

where Qi ∈ Γ(X,L⊗D)Q. It is an injective homomorphism due to our assumed Q(x)-linear independence of the formal functions fi(x).

We filter F by the x = 0 vanishing order of the formal sections of L⊗D| X

:

0

FQ = FQ(0) ⊇ FQ(1) ⊇ ··· ⊇ FQ(n) ⊇ ··· .

Concretely, FQ(n) = SpanQ{xk−D | k ≥ n}. The graded piece FQ(n)/FQ(n+1) is a one dimensional Q-vector space generated by the image of xn−D under the quotient

map. We take the Euclidean lattice structure on FQ(n)/FQ(n+1) given by the free rank one Z-module generated by the image of xn−D and the Euclidean norm with ∥xn−D∥ = 1. Note that these Euclidean lattice structures on graded piece are all induced from the free Z-module F = x−DZ x and the Euclidean norm on x−DR[x] that has {xn}n∈Z

for an orthonormal basis.

≥−D

As in § 7.2.11, we use ED(n) := ψD−1 FQ(n) ∩ ED to denote the preimage of FQ(n) in ED under ψD. For each n ∈ N, the evaluation map (7.3.8) induces an injective homomorphism

ψD(n) : ED(n)/ED(n+1) → FQ(n)/FQ(n+1).

In particular, as in (3.1.4), we have rank ED(n)/ED(n+1) ∈ {0,1}. Let

VD := n ∈ N | rank ED(n)/ED(n+1) = 1 .

We have #VD = rankED = m(D + 1).

We now provide upper bounds on the evaluation heights h∞(ψD(n)) and hfin(ψD(n)), where hfin(ψD(n)) := v∈M

Q,v∤∞ hv(ψD(n)).

The archimedean evaluation height bound stems from the work of Bost and Bost–Charles:

h∞(ψD(n)) ≤ −nlog |φ′(0)| + O(1)φ · O(1)φ D + o(D). (7.3.9)

The proof details for our specific setting are in either § 7.4 (Lemma 7.4.1, specializing to r = 1) or in § 8.2.11) (specializing to d = 1), where respectively we will need a refinement of this estimate to incorporate convexity and handle the high dimensional setup. For the original source we refer to the two paragraphs following

- Theorem 8.2.2 on page 127 in [BC22], which in turn summarize the relevant sections of [Bos20]. The specific bound is essentially [Bos20, §10.5.5, Theorem 10.5.3, Corollary 10.5.4].


Next we estimate hfin(ψD(n)). For each prime p, by the definition of hp, our task

is to consider an arbitrary element (Qi)1≤i≤m ∈ ED(n) ∖ ED(n+1), and to provide an upper bound on log |cn|p, where cn denotes the (leading order n) coefficient of xn in mi=1 fiQi = cnxn + ....

Recall the notation of the indices cutoffs uj ∈ {0,1,...,m}, for 1 ≤ j ≤ r, from the statement of Theorem 6.0.2. Let hi be the index in {0,1,...,r} defined by uh

&lt; i ≤ uh

i+1. The ultrametric triangle inequality for | · |p directly gives

i

log |cn|p log p

 

 

 

  + valp

hi

r

(n − k)e

i

≤ max

[1,...,bj(n − k)] ·

valp

[1,...,yjD]

[1,...,ξD]ei





1≤i≤m 0≤k≤min{n−1,D}

j=1

j=hi+1

r

[max{n − D,1},...,n] [1,...,ξD]

≤

valp ([1,...,bh max{n,(yh/bh)D}]) + max

ei valp

. (7.3.10)

1≤i≤m

h=1

Note that for n1/2 &lt; p ≤ ξD we have valp ([max{n − D,1},...,n]/[1,...,ξD]) ≤ 0. Since all terms under the p-adic valuation in (7.3.10) are independent of p, the prime number theorem gives

r

hfin(ψD(n)) ≤

log([1,...,bh max{n,(yh/bh)D}])

h=1

valp([max{n − D,1},...,n])log p + o(n)

+ max

ei

1≤i≤m

p&gt;max{n1/2,ξD}

r

≤

bh max{n,(yh/bh)D}

h=1

+ max

ei

log p + o(n + D).

1≤i≤m

p&gt;max{n1/2,ξD}, p|[max{n−D,1},...,n]

By Lemma 5.0.4, we have for n ≥ max{ξ,1}D

 

 

 D

⌊(n/D−1)/ max(1,ξ)⌋

hfin(ψD(n)) ≤ max

ei

1/j

1≤i≤m

j=1

+

n ⌊(n/D + (ξ − 1)+)/max(1,ξ)⌋

(7.3.11)

− ξD

+

r

bh max{n,(yh/bh)D} + o(n + D);

+

h=1

Again by Lemma 5.0.4 (taking k = n − 1), we have for min{ξ,1}D ≤ n &lt; D

hfin(ψD(n)) ≤ max

ei (n − ξD)+

1≤i≤m

(7.3.12)

r

bh max{n,(yh/bh)D} + o(n + D);

+

h=1

for n &lt; ξD the estimate is just

r

hfin(ψD(n)) ≤

bh max{n,(yh/bh)D} + o(n) + o(D). (7.3.13) Andr´e’s Corollary 2.6.1, proved in Appendix B but also in the self-contained

h=1

- Lemma 7.3.17 below, permits us to apply the Chudnovsky–Osgood Theorem 3.2.13


### on functional bad approximability. In the D → ∞ asymptotic, by the continuity of v  → Iuv(w), this entails the total evaluation height upper bounds

m2 2

h∞(ψD(n)) ≤ −

log |φ′(0)| + m(O(1) · O(1)) D2 + o(D2). (7.3.14)

n∈VD

and

r

m

hfin(ψD(n)) ≤ max

ei Iξm(ξ) +

max{s,yh/bh}ds D2 + o(D2)

bh

1≤i≤m

0

n∈VD

h=1

r

- 1

- 2


σmm2 +

yh2/bh D2 + o(D2). (7.3.15)

ei Iξm(ξ) +

= max

1≤i≤m

h=1

Let us give more details on how to obtain (7.3.15) using Theorem 3.2.13; the verbatim reasoning applies also to (7.3.14) and to other similar evaluation height estimates in the rest of the section. Firstly, Lemma 7.3.17 and our standing assumptions in Theorem 7.0.1 imply that f1,...,fm are holonomic functions. Let ε and C(ε) be as in the statement of Theorem 3.2.13. Throughout this section, the evaluation heights h∞(ψD(n)) and hfin(ψD(n)) get asymptotically upper-estimated with

- (D + n) implicit error terms, and with certain explicit nonnegative main terms that are, in all cases, certainly ≥ −C′D, uniformly in D ≫ 1 and ε; in these estimates, C′ as well as the decay rates in the o(D +n) of the error terms only depend
- n m,{fi}, and φ. (For the hfin(ψD(n)) situation under current highlight, we may of course simply take C′ = 0; we keep C′ to illustrate how the argument in the other situations.) For any ε &gt; 0, Theorem 3.2.13 gives VD ⊂ [0,(m+ε)(D+1)+C(ε)] with


hfin(ψD(n)) is majorized by the 0 ≤ n ≤ (m+ε)(D+1)+C(ε) sum of (7.3.11), resp. (7.3.12), (7.3.13), minus the overcount of at most ε(D+1)+C(ε) terms, to all of which we apply the ≥ −C′D lower bound to compensate. In the situation at hand, we get asymptotically

#VD = m(D + 1). Thus the total evaluation height n∈V

D

hfin(ψD(n))

n∈VD

r

ei Iξm+ε+C(ε)/D(ξ) +

≤ max

bh

1≤i≤m

h=1

+ C′D(ε(D + 1) + C(ε)) + o(D2).

m+ε+C(ε)/D

max{s,yh/bh}ds D2

0

By the continuity of Iuv(w) in v, we derive with an arbitrary ε &gt; 0 the upper estimate

n∈VD hfin(ψD(n)) D2 ≤ max

r

m+ε

max{s,yh/bh}ds +C′ε.

ei Iξm+ε(ξ) +

bh

lim

D→∞

1≤i≤m

0

h=1

As the left-hand side is independent of the choice of ε in Theorem 3.2.13, we can let ε → 0 and obtain

n∈VD hfin(ψD(n)) D2 ≤ max

r

m

ei Iξm(ξ) +

max{s,yh/bh}ds.

lim

bh

D→∞

1≤i≤m

0

h=1

This is exactly (7.3.15).

Now Bost’s slopes inequality (7.2.14) reads, in our situation: deg ED ≤

hfin(ψD(n)). (7.3.16)

h∞(ψD(n)) +

n∈VD

n∈VD

Combining the upper bounds (7.3.7), (7.3.14), and (7.3.15), and picking out the coefficients of the leading D2 of the D → ∞ asymptotic, we derive by Bost’s inequality (7.2.14) the upper bound

m

(log |φ′(0)| − σm)m2 ≤ m O(1)φ · O(1)φ + 2 ξ

ei Iξm(ξ)

ei + max

1≤i≤m

i=1

r

r

yh2/bh − 2

+

uhyh .

h=1

h=1

The quadratic form rh=1 yh2/bh − 2 rh=1 uhyh reaches its minimum when yh = uhbh for all 1 ≤ h ≤ r, and thus with (7.3.5) we obtained the desired bound. □

- Lemma 7.3.17. If log |φ′(0)| &gt; σm, then all the fi are holonomic. (See also Corollary 2.6.1 and its proof in Appendix B.)


Proof. Applying the differential operator xdxd ei to remove the terms ne

from the denominators of the coefficients of fi, we may and do assume — with no loss of generality for the goal of proving the present lemma — that e = 0. The following then is the familiar calculation as in Appendix B, which in effect gives another proof of (B.0.1), now in the framework of Bost’s slopes inequality. For our concrete purposes here, we need for every i to construct a Q(x)-linear dependency among the derivatives fi,fi′,fi′′,.... Suppose to the contrary that all those derivatives are Q(x)-linearly independent. With an arbitrary m′ ∈ N, we apply a stripped down form of the main argument of the present section, now to the rank-(m′ +1)D evaluation module

i

m′

fi(j)Z[x]&lt;D,

ED =

j=0

equipped with the Euclidean norm in which {fi(j)xk} is an orthonormal basis of ED ⊗Z R.

Then deg (ED) = 0, and for any n ∈ VD, we have by the Poisson–Jensen formula (see for instance29 [CDT21, § 2.4]),

h∞(ψD(n)) ≤ −nlog |φ′(0)| + D

log+ |φ(z)|µHaar(z) + o(n + D) and by the prime number theorem,

T

hfin(ψD(n)) ≤ σmn + o(n).

29We take d = 1 and p(x) = x in [CDT21]. There is a minor difference with the assumptions in [CDT21]: we supposed there fi(φ(z)) to be holomorphic on |z| ≤ 1, whereas here we only assume that fi(φ(z)) are meromorphic on |z| &lt; 1. For all our estimates on archimedean heights in § 7, this difference is insignificant up to the error term of o(n+D). The point is that for any ε &gt; 0, we have fi(φ((1 − ε)z)) meromorphic on |z| ≤ 1. There are at most finitely many meromorphic poles of all fi(φ((1−ε)z)) in some neighborhood of D, and we may take a polynomial h(z) ∈ C[z] with h(0) = 1 and such that h(z)fi(φ((1 − ε)z)) are all holomorphic on a neighborhood of |z| ≤ 1. We observe that replacing all fi(φ(z)) by h(z)fi(φ((1 − ε)z)) yields the same archimedean estimate once we let ε → 0 at the end. See the proof of Lemma 7.4.1 for details.

Fix an ϵ &gt; 0 with log |φ′(0)| &gt; σm + ϵ. Then there is an N0 ∈ N such that, for all n ≥ N0, we have

h∞(ψD(n)) ≤ −nlog |φ′(0)| + D

log+ |φ(z)|µHaar(z) + (ϵ/2)n + o(D);

T

hfin(ψD(n)) ≤ (σm + ϵ/2)n. Hence, for all n ∈ N,

h∞(ψD(n)) ≤ −nlog |φ′(0)| + D

log+ |φ(z)|µHaar(z) + (ϵ/2)n + o(D);

T

hfin(ψD(n)) ≤ (σm + ϵ/2)n + o(D). By the slopes inequality (7.2.14) and log |φ′(0)| &gt; σm + ϵ, it ensues that

∞

rank(ED(n)/ED(n+1)) · h(ψD(n)) =

h(ψD(n))

0 = deg (ED) ≤

n=0

n∈VD

log+ |φ(z)|µHaar(z) + o(D2)

n (log |φ′(0)| − σm − ϵ) + (m′ + 1)D2

≤ −

T

n∈VD

 

 (log |φ′(0)| − σm − ϵ) + (m′ + 1)D2

(m′+1)D−1

log+ |φ(z)|µHaar(z) + o(D2)

≤ −

n

T

n=0

(m′ + 1)D 2

log+ |φ(z)|µHaar(z) + o(D2)

(log |φ′(0)| − σm − ϵ) + (m′ + 1)D2

= −

T

(7.3.18) Comparing the leading asymptotic order D2 coefficients and then letting ϵ → 0, we have

2 T log+ |φ(z)|µHaar(z) log |φ′(0)| − σm

m′ + 1 ≤

&lt; ∞, contrary to our assumption that m′ could be arbitrarily large. □

- Example 7.3.19. For the case (see § 13)

b :=

0 2 2 2 2 2 2 2 2 2 2 2 2 2 0 0 0 2 2 2 2 2 2 2 2 2 2 2

t

of relevance to the proof of Theorem A, we compute

τ♭(b) = (2 + 2) −

2 · 12 + 2 · 32 142

=

191 49

.

- Example 7.3.20. For the case (see § 14.5)


b :=

0 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 0 0 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2

t

of relevance to the proof of Theorem C, we also compute

2 · 12 + 2 · 32 172

τ♭(b) = (2 + 2) −

=

1136 289

.

## 7.4. The convexity enhancement of the Bost–Charles bound. We follow the

same outline as in § 7.3, working with the same evaluation module ED and using the same non-archimedean evaluation heights estimate. The improvement is from the optimal use of the dilated maps φr(z) := φ(rz) at the step of the archimedean evaluation height estimate.

In order to estimate ψD(n) at the vanishing filtration jumps n ∈ VD, we consider

Qi ∈ Z[x−1]≤D = Γ(P1Z,O(D)) such that s := mi=1 fiQi = cnxn + ... has exact vanishing order n at x = 0. We can view s as a formal section of O(D), and then

s(x) · xD is canonically a formal function. Recall that we have endowed ED with a Euclidean norm induced by the Hermitian line bundle L = O(1), on which the Hermitian metric is induced by φ∗ log+ |z|−1. By extension, we define Lr to be the line bundle O(1) equipped with the Hermitian metric induced from (φr)∗ log+ |z|−1. Explicitly:

 −

  =

1 |z|

log+

|z/r|.

∥1(y)∥L

:= exp

r

z∈φ−r 1(y)

z∈D(0,r), φ(z)=y

- As a generalization of (7.3.9), we have the following archimedean evaluation


height estimate in which we can take the optimal radius parameter r = r(n):

- Lemma 7.4.1. For any 0 &lt; r ≤ 1, we have


h∞(ψD(n)) ≤ −nlog |φ′r(0)| + D(L · Lr) + o(D). Proof. We assumed the functions φ∗fi(z) = fi(φ(z)) to be meromorphic on |z| &lt; 1. Let us firstly remark that we can reduce the proof to the stronger assumption that φ∗fi ∈ M(D), namely that fi(φ(z)) is meromorphic on an open neighborhood of |z| ≤ 1, for all 1 ≤ i ≤ m. Indeed, in the following proof, for r &lt; 1, we only use the assumption that the φ∗fi are meromorphic on an open neighborhood of |z| ≤ r; therefore we only need to discuss the reduction step for r = 1. Of course this particular r = 1 case is indeed the estimate by Bost and Charles recalled in (7.3.9). Nevertheless, we spell out a limit argument for deducing the r = 1 case from the r &lt; 1 case, for the same reduction can be applied in the proofs in §§ 7–8 to allow us to assume φ∗fi ∈ M(D). Note that

log |φ′r(0)| = log |φ′(0)|, lim r→1

L · Lr = L · L.

lim

r→1

Therefore, the r → 1− limit of the inequality on h∞(ψD(n)) gives

h∞(ψD(n)) ≤ −nlog |φ′(0)| + D(L · L) + o(n + D). This gives the desired inequality with r = 1 since o(n + D) = o(D) by Theorem 3.2.13 and Lemma 7.3.17.

And so we start from the meromorphy φ∗fi ∈ M(D) of all pullbacks. Choose and fix a holomorphic function h ∈ O(D) such that h(0) = 1 and all h·φ∗fi ∈ O(D) are holomorphic. We follow the notation hr(z) := h(rz) for r ∈ (0,1] and z ∈ D. Then, for any s = mi=1 fiQi = cnxn + ... as above, z−nhr(z) · φ∗r s(x) · xD ∈ O(D) is a holomorphic function whose z = 0 value equals cnφ′r(0)n ̸= 0. Therefore log z−nhr(z) · φ∗r s(x) · xD is a subharmonic function on D.

We modify the computation in [Bos20, §10.5.5]. Instead of using φ as in loc. cit., we apply the Poisson–Jensen formula — or the subharmonic property — to

this subharmonic function log |z−nhrφ∗r(s(x) · xD)|. This gets us the upper bound log |cn| ≤ −nlog |φ′r(0)| +

log |hrφ∗r(s(x) · xD)|µHaar

T

(7.4.2)

= −nlog |φ′r(0)| +

log |φ∗r(s(x) · xD)|µHaar + O(1).

T

Now we claim the identity D(L · Lr) = −

log ∥φ∗rx−D∥φ

∗rL⊗DµHaar. (7.4.3) To prove it, we start from the Poincar´e–Lelong formula that gives:

T

i π

∗rL⊗D = −c1 φ∗rL⊗D ,

∂∂ log ∥φ∗r(x−D)∥φ

i π

∂∂ log+ |z|−1 = −δ0 + µHaar. Therefore, by the Green–Stokes formula, we find

log ∥φ∗rx−D∥φ

−

∗rL⊗DµHaar

T

i π

∂∂ log+ |z|−1 − log ∥φ∗rx−D∥φ

−log ∥φ∗rx−D∥φ

∗rL⊗D|z=0

=

∗rL⊗D

D

i π

∗rL⊗D log+ |z|−1 + deg φ∗rL⊗D|z=0

∂∂ log ∥φ∗rx−D∥φ

−

=

D

log+ |z|−1c1(φ∗rL⊗D) + deg L⊗D|x=0

=

D

= D · (ι,φr)∗L · ([0],log+ |z|−1) = D · L · (ι,φr)∗([0],log+ |z|−1) = D · L · Lr .

proving (7.4.3). At this point, by (7.4.2) and the pointwise decomposition

log |φ∗r(s(x) · xD)| = log ∥φ∗rs∥φ

∗rL⊗D − log ∥φ∗rx−D∥φ

∗rL⊗D (7.4.4) inside the T integrands, the lemma follows if we prove an o(D) bound on the T integral of the first term on the right-hand side of (7.4.4) under the assumption ∥s∥ ≤ 1.

If in place of the integration measure µHaar we had a continuous measure µ on D, we would have had a constant C such that Cφ∗ν ≥ µ, and then we would have had

- 1

- 2


∥Qi∥2L ν

0 ≥ log ∥s∥ ≥ max

log ∥Qi∥ =

max

log

1≤i≤m

1≤i≤m

X(C)

- 1

- 2


≥ C′ +

∥φ∗s∥2φ

∗L µ ≥ C′ +

log ∥φ∗s∥φ∗L µ,

log

D

T

where C′ is a constant depending only on m,fi,C, and is independent of D. We obtain the desired bound with µHaar in place of µ upon approximating log+ |z1| (the Green function of µHaar) by smooth Green functions. See § 8.2.11 for details. □

Next, we explicitly calculate the arithmetic intersection number L · Lr :

- Lemma 7.4.5. For 0 &lt; r ≤ 1, we have


log |φ(z) − φ(rw)|µHaar(z)µHaar(w). Proof. Recall from the discussion above that we have, straight from the definition, L · Lr =

L · Lr =

T2

log+ |z|−1c1(φ∗rL) + deg (L|x=0).

D

From the definition of L and the functorial behavior of the Chern form under pushforward [BC22, Proposition 3.4.5(2)], we have

c1(φ∗rL) = φ∗rφ∗µHaar, L · Lr =

log+ |z|−1φ∗rφ∗µHaar + deg (L|x=0).

D

Recall again from the discussion above, and from ∥1(x)∥L = z∈D,φ(z)=x |z| and using the Poisson–Jensen formula, that

 (φ(z))−1

 

deg (L|x=0) = −log ∥x−1∥L x=0 = −log

|z|

x=0

z∈D, φ(z)=x

= log |φ′(0)| +

log |z|−1

0̸=z∈D, φ(z)=0

log |φ(z)|µHaar(z), where both the product and sum count with multiplicities.

=

T

We follow the same computation as in [BC22, §5.4 and Example 5.3.2.1]. Note that on C2 (with coordinates x,y), we have

i π

∂∂ log |x − y|−1 = −δ∆(C), where ∆(C) denotes the diagonal divisor on C2.

For every z ∈ T ⊂ D, we have (here we also view φ(z) as the constant function that maps all points on D to φ(z))

φ∗rφ∗δz = φ∗rδφ(z) = (φr,φ(z))∗δ∆(C)

i π

= (φr,φ(z))∗

∂∂ log |x − y| =

i π

∂∂ log |φr(w) − φ(z)|.

Therefore for a fixed z, by using the Green–Stokes formula (it is alright here even though the Green functions are not smooth like in [BC22]), we have

log+ |w|−1φ∗rφ∗δz =

D

=

i π

log+ |w|−1

∂∂ log |φr(w) − φ(z)|

D

i π

∂∂ log+ |w|−1 · log |φr(w) − φ(z)|

D

=

=

(µHaar(w) − δw=0) · log |φr(w) − φ(z)|

D

log |φr(w) − φ(z)|µHaar(w) − log |φ(z)|.

T

We now integrate over z on T and then we have

log+ |w|−1φ∗rφ∗µHaar =

D

log |φr(w) − φ(z)|µHaar(z)µHaar(w)

T2

−

log |φ(z)|µHaar(z). We arrive at the claimed formula

T

L · Lr =

=

log+ |z|−1φ∗rφ∗µHaar +

D

log |φ(z)|µHaar(z)

T

log |φr(w) − φ(z)|µHaar(z)µHaar(w).

T2

□

Proof of Theorems 7.1.6 and 7.1.10. By Lemma 7.1.4, we have that T(r,φ) as a function in log r is nondecreasing and convex. Therefore it suffices to prove Theorem 7.1.6. By Lemmas 7.4.1 and 7.4.5, using the slopes notation (7.1.7), we have

that for n/D ∈ [αk,αk+1], the optimal bound for h∞(ψD(n)) is obtained by using rk among 0 ≤ k ≤ l; here we set α0 = 0,αl+1 = m. Note, once again, that by Corollary 2.6.1 and Theorem 3.2.13 we have (for any ε &gt; 0 and D ≫ε 1) the containment VD ⊂ [0,(m + ε)(D + 1) + C(ε)]. For n ∈ [mD,(m + ε)(D + 1) + C(ε)], we use the bound for h∞(ψD(n)) obtain with the full radius rl = 1. Letting ε → 0, by a similar argument to the proof of Theorem 7.0.1 (see the proof of (7.3.15)), we deduce from Lemmas 7.4.1 and 7.4.5 and a straightforward computation that

hfin(ψD(n))

n∈VD

l

m2 2

- 1

- 2


log |φ′(0)| +

(αk2+1 − αk2)log rk D2 + o(D2)

≤ −

(αk+1 − αk) T(rk,φ) −

k=0

l

m2 2

- 1

- 2


log |φ′(0)| + m T(1,φ) −

αk2(log rk − log rk−1) D2 + o(D2).

= −

k=1

Then the desired bound follows this estimate combined with (7.3.15) and (7.3.7). □

Example 7.4.6. In the proof of Theorem A, we use φ as in § A.5, where we have

L · L = 11.844... and m = 14.

We first apply Theorem 7.1.6 with l = 1 and r0 = e−1/2,r1 = 1. We compute Le−1/2 · L = 10.5739...,

and the slope

α1 = L · L − Le−1/2 · L log r1 − log r0

= 2.5410.... Therefore, the convexity saving is

1

mα12(log r1 − log r0) log |φ′(0)| − τ(b;e)

= 0.27243....

In other words, we obtain the proof by contradiction with L · L − m1 α12(log r1 − log r0) log |φ′(0)| − τ(b;e)

= 13.99303... − 0.27243... = 13.7206... &lt; 14.

(7.4.7) We refine this further by taking more radii:

r0 = e−1, r1 = e−1/2, r2 = e−1/4, r3 = 1.

- At these radii, we compute the corresponding Bost–Charles characteristic integrals: T(r3,φ) = L,L = 11.844..., T(r2,φ) = Le−1/4 · L = 11.049..., T(r1,φ) = Le−1/2 · L = 10.573..., T(r0,φ) = Le−1 · L = 9.8766...;


and the corresponding slopes: α1 = 1.3943...,α2 = 1.9018...,α3 = 3.1802.... We thus derive the following convexity saving in the holonomy bound:

3 k=1 αk2(log rk − log rk−1)

1 m

= 0.37171...; In other words, the refined holonomy bound is

log |φ′(0)| − τ(b;e)

13.99303... − 0.37171... = 13.621... (7.4.8)

- Example 7.4.9. In order to prove Theorem A, as discussed in Remark A.5.2, we could try to only use the 9 functions (without integrations). Then Theorem 7.1.6 with l = 3 in the above example gives


11.844... − 19 3k=1 αk2(log rk − log rk−1) log 256 · 54483394535355866080000000008658833407565631122430056127 − 2 · 157/81

= 9.4203... &lt; 10,

which comes nearer to the 9 threshold but it remains insufficient to draw a contradiction with 9 functions. This is why we need the integrations idea.

- 7.5. Binomial metrics: proof of Theorem 7.1.13. We recall our assumption on the denominator types of {fi}. Set u0 := 0 and ur+1 := m. For 0 ≤ h ≤ r, if uh &lt; i ≤ uh+1, then


∞

xn nei[1,...,b1 · n]···[1,...,bh · n]

, ai,n ∈ Z.

fi(x) = ai,0 +

ai,n

n=1

We take our evaluation module to be the following free Z-module of rank mD:

uh+1

r

### [1,...,ξD]e

i

ED =

fi Z[x]&lt;D.

[1,...,uh+1bh+1D]···[1,...,urbrD]

i=uh+1

h=0

We endow ED with the Euclidean norm that has {fixk}1≤i≤m,0≤k&lt;D as an orthogonal basis with vector lengths ∥xk∥ = eD(λt

r+µt), where t = k/D. Recall from our assumption that λ &gt; 0 and r &gt; 1. We use ED to denote this Euclidean lattice.

Applying the defining formula (7.2.3) of deg ED to the Q-basis {fixk}1≤i≤m,0≤k&lt;D of ED ⊗ Q, we compute, as D → ∞:

 

 D2

r−1

r

1

λtr + µtdt D2 +

deg ED = −m

(uh+1 − uh)

ujbj

0

h=0

j=h+1

m

(7.5.1)

ei D2 + o(D2)

− ξ

i=1

r

m

µ 2

λ r + 1

D2 +

u2hbh − ξ

ei D2 + o(D2).

= −m

+

i=1

h=1

Again we let FQ := Q x , and we filter it by the x = 0 vanishing order:

FQ = FQ(0) ⊇ FQ(1) ⊇ ··· ⊇ FQ(n) ⊇ ··· , where

FQ(n) := SpanQ{xk : k ≥ n}.

The graded piece FQ(n)/FQ(n+1) is a one dimensional Q-vector space generated by the image of xn under the quotient map. The Euclidean lattice structure on

FQ(n)/FQ(n+1) is given by the free rank one Z-module generated by the image of xn and the Euclidean norm with ∥xn∥ = 1. This is the same as in § 7.3 up to a shift by −D in the power of x.

As in § 7.3, we the have natural injective evaluation map ψD : ED → FQ, inducing injections on the graded pieces ψD(n) : ED(n)/ED(n+1) → FQ(n)/FQ(n+1). We still have rankED(n)/ED(n+1) ∈ {0,1}, and the cardinality #VD = rankED = mD of the vanishing filtration jumps set VD = n ∈ N : rankED(n)/ED(n+1) = 1 .

We now provide upper bounds on the evaluation heights h∞(ψD(n)) and hfin(ψD(n)). For v ∈ MQ, by the definition of the local evaluation height hv, we consider an arbitrary (Qi)1≤i≤m ∈ ED(n) ∖ ED(n+1), and our task is to provide an upper bound on log |cn|v −log ∥(Qi)1≤i≤m∥ED,v, where cn denotes the coefficient of xn in

m i=1 fi(x)Qi(x), and | · |v is the usual v-adic norm on Q.

For v = ∞, we use the equivalent interpretation of h∞(ψD(n)) by considering any (Qi)1≤i≤m ∈ ED,(n)R ∖ ED,(n+1)R with ∥(Qi)1≤i≤m∥ED,∞ ≤ 1, and providing an upper bound on log |cn|∞, which is then our upper bound for h∞(ψD(n)). By definition of our binomial metric, upon writing momentarily t := k/D, the unit ball condition ∥(Qi)1≤i≤m∥ED,∞ ≤ 1 implies the bounds |αi,k|∞ ≤ e−D(λt

r+µt) on the coefficients of Qi(x) = Dk=0−1 αi,kxk, for all 1 ≤ i ≤ m.

For simplicity of notation, we write fi(x) = ∞n=0 a′i,nxn. By assumption, all fi converge on the closed disc D(0,ρ) for all ρ &lt; R. We use this information to derive an upper bound on h∞(ψD(n)) which is useful on a certain range of n/D. The analyticity on Dρ means that |a′i,k|∞ = Oρ(ρ−k), where the implicit constant only depends on ρ,f1,...,fm, but not on k. Hence, for arbitrary n ∈ N, we derive from

min(n,D−1)

m

αi,ka′i,n−k, thus |cn|∞ ≤ mD max

|αi,k|∞·|a′i,n−k|∞.

cn =

1≤i≤m, 0≤k≤min (n,D−1)

i=1

k=0

the following archimedean evaluation heights bound:

h∞(ψD(n)) ≤ max

{−λtr − µt − (n/D − t)log ρ} D + oρ(D). (7.5.2) The function of t ∈ [0,min{1,n/D}] under the maximum is concave, and in

0≤t≤min{1,n/D}

particular unimodal. From here it is easy to justify the ρ → R− limit:

h∞(ψD(n)) ≤ max

{−λtr − µt − (n/D − t)log R} D + o(n + D).

0≤t≤min{1,n/D}

(7.5.3) We include the details of this limiting argument as it also reveals the limit point ρ = R− to indeed be the optimal choice to make in (7.5.2) across ρ ∈ (0,R). Let us denote the maximizers of the unimodal functions under the curly brackets in (7.5.3) and (7.5.2) to be at t := tR and t := tρ, respectively. We have, noting that by definition 0 ≤ tR,tρ ≤ min{1,n/D}:

{−λtr − µt − (n/D − t)log ρ} ≥ −λtrR − µtR − (n/D − tR)log ρ

max

0≤t≤min{1,n/D}

{−λtr − µt − (n/D − t)log R} ≥ max

= (log R − log ρ)(n/D − tR) + max

0≤t≤min{1,n/D}

{−λtr − µt − (n/D − t)log R)}, and similarly,

0≤t≤min{1,n/D}

{−λtr − µt − (n/D − t)log R} ≥ −λtrρ − µtρ − (n/D − tρ)log R

max

0≤t≤min{1,n/D}

{−λtr − µt − (n/D − t)log ρ} ≥ −(log R − log ρ)(n/D) + max

= −(log R − log ρ)(n/D − tρ) + max

0≤t≤min{1,n/D}

{−λtr − µt − (n/D − t)log ρ}.

0≤t≤min{1,n/D}

This proves (7.5.3), and also the optimality of taking the limit ρ → R− in (7.5.2). Continuing with the proof, we set s := n/D, and recall our notation

χ0 := min 1,

max{0,log R − µ} λr

1/(r−1)

from the statement of the theorem under proof. Its meaning is the following. By the same computation as in the proof of Lemma 7.1.15, the following archimedean evaluation height bound is valid in the range s ≥ χ0:

h∞(ψD(n)) ≤ Γ(log R,r,λ,µ) − slog R D + o(n + D); (7.5.4) whereas in the range 0 ≤ s ≤ χ0, the following improvement holds:

h∞(ψD(n)) ≤ (−λsr − µs)D + o(n) + o(D). (7.5.5)

Saying that s ∈ [0,χ0] is the domain of improvement of (7.5.5) over (7.5.4) is exactly the definition of χ0.

For the range s &gt; χ0, we instead use the Poisson–Jensen formula applied to the logarithm of the holomorphic function

h(z) · φ∗

m

fiQi · z−n ∈ O(D),

i=1

where an arbitrary h ∈ O(D) is fixed subject to h(0) = 1 and h · φ∗fi ∈ O(D) for all i = 1,...,m. We derive the usual bound (here we also use | · |∞ to denote the usual absolute value on C):

log |cn|∞ ≤ −nlog |φ′(0)| +

≤ −nlog |φ′(0)| +

≤ −nlog |φ′(0)| +

m

h · φ∗

µHaar

fiQi

T

i=1

∞

(log |αi,k|∞ + k log |φ(z)|∞)µHaar + o(D)

max

1≤i≤m,0≤k≤min{n,D−1}

T

(D(−λ(k/D)r − µ(k/D)) + k log |φ(z)|∞)µHaar + o(D).

max

0≤k≤min{n,D−1}

T

Therefore, by the definition of T(φ;r,λ,µ) via the Legendre transform Γ(x;r,λ,µ) of the binomial metric weight function λtr + µt, we derive the following for our upper bound on all the archimedean evaluation heights:

h∞(ψD(n)) ≤ −nlog |φ′(0)| + DT(φ;r,λ,µ) + o(D). (7.5.6) Note that bound (7.5.4) is better than (7.5.6) if and only if

T(φ;r,λ,µ) − Γ(log R;r,λ,µ) log |φ′(0)| − log R

n D ≤ χ1 :=

.

Hence, by Theorem 3.2.13 (letting ε → 0 right after taking D → ∞), we have

h∞(ψD(n))

D−2

limsup

D→∞

n∈VD

χ0

χ1

(−λsr − µs)ds +

≤

Γ(log R;r,λ,µ) − slog R ds

0

χ0

m

T(φ;r,λ,µ) − slog |φ′(0)| ds

+

χ1

(T(φ;r,λ,µ) − Γ(log R;r,λ,µ))2 2(log |φ′(0)| − log R)

m2 2

log |φ′(0)| −

= mT(φ;r,λ,µ) −

- 1

- 2 −


1 r(r + 1)

− χ0Γ(log R;r,λ,µ) + χ20(log R − µ)

.

(7.5.7)

Next we turn to estimating hfin(ψD(n)). Considering an arbitrary (Qi)1≤i≤m ∈

ED(n) ∖ ED(n+1), our task is for each prime p to provide an upper bound on log |cn|p. Since the Z-lattice ED here has essentially the same structure as the one in § 7.3, the argument there yields for the total finite evaluation height the upper bound:

limsup

D→∞

- 1

- 2


hfin(ψD(n)) ≤

D−2

n∈VD

σmm2 +

r

u2hbh + max

ei Iξm(ξ). (7.5.8)

1≤i≤m

h=1

We plug (7.5.1), (7.5.7), and (7.5.8) into (7.2.14) and derive:

r

m

m2 2

1 m2

2 m2

log |φ′(0)| − σm +

u2hbh −

ei Iξm(ξ))

(ξ

ei + max

1≤i≤m

i=1

h=1

(T(φ;r,λ,µ) − Γ(log R;r,λ,µ))2 2(log |φ′(0)| − log R)

λ r + 1

µ 2 −

≤m T(φ;r,λ,µ) +

+

- 1

- 2 −


1 r(r + 1)

− χ0Γ(log R;r,λ,µ) + χ20(log R − µ)

,

which rearranges into the claimed bound on m. □

- Example 7.5.9. In the proof of Theorem A, we use φ as in § A.5, and recall that m = 14,


5448339453535586608000000000 8658833407565631122430056127

log |φ′(0)| = log 256 ·

191 49

27 80

+

,

τ(b;e) =

,

and that all fi have convergence radii at least R := 4. Select the following for the binomial metric weight parameters:

r = 4.7,λ = 10,µ = −4.5. A numerical computation gives

with

T(φ;4.7,10,−4.5) = 6.5316..., Γ(log 4;4.7,10,−4.5) = 2.6429...,

χ1 = 1.0522..., χ0 = 0.57035...,

meeting the special assumptions that we made in Theorem 7.1.13, and supplying the holonomy bound m ≤ 13.8527... &lt; 14. The contradiction supplies a proof of Theorem A (see § 13), with a better numeric than when we use Theorem 7.0.1 alone like in § A.5, prior to the convexity enhancement by Theorem 7.1.10.

If we only work with 9 functions as in Remark A.5.2, with the same parameters

above replacing m = 9,τ(b′;0) = 2 · 15781 , we have the bound in Theorem 7.1.13 is 9.5234... &lt; 10, but not enough to draw a contradiction to deduce Theorem A.

△

- 7.6. A further improvement. The setup is similar to Theorem 7.1.6: fix a set


of subradii 1 = rl &gt; rl−1 &gt; ··· &gt; r0 &gt; 0. The following is the counterpart — and ultimate sharpening — of the archimedean term in the refined bound from § 6. In place of using the Hermitian line bundle L = (ι,φ)∗([0],log+ |z|−1), we introduce weights s0,...,sl ∈ [0,1] with total mass lh=0 sh = 1, and use the s-weighted average of the Hermitian line bundles defined by the restricted maps φ(rkz):

l

L′ :=

Lr⊗hsh.

h=0

Here, by a mild abuse of R-line bundle notation, this is the line bundle L = O(1) over X with Hermitian metric defined by

l

∥ · ∥s

∥ · ∥L′ :=

Lrh.

h

h=0

As in § 7.4, for 1 ≤ k ≤ l, set

βk := L′ · Lrk − L′ · Lrk−1 log rk − log rk−1

l h=0 sh(Lrh · Lrk − Lrh · Lrk−1

) log rk − log rk−1

=

. (7.6.1)

We note that by the same argument30 as in Lemma 7.4.5 we have

Lrh · Lrk

=

log |φ(rhz) − φ(rkw)|µHaar(z)µHaar(w).

T2

Therefore, since all sh ≥ 0, Lemma 7.1.4 on convexity shows that 0 ≤ β1 ≤ β2 ≤ ··· ≤ βl.

As in Theorem 7.1.6, we assume βl ≤ m. (If this condition fails, it usually serves as a stronger bound on m anyhow.) We extend the notation by setting β0 := 0 and βl+1 := m. For n/D ∈ [βk,βk+1), we estimate the archimedean evaluation height in terms of φr

. Namely, the proof of Lemma 7.4.1 with L replaced by L′ gives

k

h∞(ψD(n)) ≤ −nlog |φ′(0)| − nlog rk + D(L′ · Lrk

) + o(D).

Similarly to the proof of Theorem 7.1.6, using Theorem 3.2.13, we have that VD ⊂ [0,(m + ϵ)D] once D ≫ϵ 1, and for n ∈ [mD,(m + ϵ)D], we continue to use the bound on h∞(ψD(n)) from taking the full radius rl = 1. As D → ∞ and then ϵ → 0, we obtain

limsup

D→∞

m2 2

h∞(ψD(n)) ≤ −

D−2

n∈VD

+

log |φ′(0)|

l

(βk+1 − βk)L′ · Lrk −

k=0

- 1

- 2


(βk2+1 − βk2)log rk.

We have the same estimate on hfin(ψD(n)) as in (7.3.15). Finally,

deg ED =

r

m 2

(L′.L′) +

uhyh − ξ

h=1

m

ei D2 + o(D2).

i=1

30These are actually the same statement upon changing φ(z) to φ(rkz) and r to rh/rk, if h ≤ k.

Hence, by the slopes inequality (7.2.14) as before, we get m2 (log |φ′(0)| − τ(b;e))

l

≤ −mL′ · L′ +

−(βk2+1 − βk2)log rk + 2(βk+1 − βk)L′ · Lrk

k=0

l

= 2mL′ · L1 − mL′ · L′ −

−βk2(log rk − log rk−1) + 2βk(L′ · Lrk − L′ · Lrk−1

)

k=1

(L′ · Lrk − L′ · Lrk−1

l

)2 log rk − log rk−1

= 2mL′ · L1 − mL′ · L′ −

k=1

l

= 2mL′ · L1 − mL′ · L′ −

βk(L′ · Lrk − L′ · Lrk−1

)

k=1

l

= mL′ · L1 − mL′ · L′ +

(βk+1 − βk)L′ · Lrk

.

k=0

(7.6.2)

Note that (7.6.2) gives a bound on m for every choice of partition s = {sh}lh=0, and it recovers the convexity saving of Theorem 7.1.6 as the special case s =

(0,0,...,0;1).

We propose the following choice of {sh}lh=0. Let us postulate the following system of l + 1 inhomogeneous linear equations in the l + 1 unknowns sh:

1 m

(βh+1 − βh), 0 ≤ h ≤ l, β0 = 0, βl+1 = m. (7.6.3) This choice is explained in Remark 7.6.7 below. We suppose the (l+1)×(l+1) coefficient matrix of this linear system to have a nonzero determinant, and furthermore that the unique solution {s∗h} has nonnegative components. This solution clearly has lh=0 s∗h = 1, and we can set our sh := s∗h in (7.6.2). The inequality (7.6.2) then reads:

sh =

l

s∗hLrk · L1. In this situation we derive the following refined holonomy bound: m ≤

m2(log |φ′(0)| − τ(b;e)) ≤ m

h=0

l h=0 s∗h · Lrk · L1

. We summarize our findings into a theorem:

log |φ′(0)| − τ(b;e)

Theorem 7.6.4. Assume the same conditions and notation as in Theorem 7.0.1. Fix a sequence of subradii 1 = rl &gt; rl−1 &gt; ··· &gt; r0 &gt; 0. Assume that the following system of l + 1 linear inhomogeneous equations in the l + 1 unknowns {sh}lh=0

- k−1

h=0

sh =

l h=0 sh(Lrh · Lrk − Lrh · Lrk−1

) log rk − log rk−1

, k = 1,...,l,

- l


m

(7.6.5)

sh = 1

h=0

has a unique solution {s∗h} ∈ [0,1]l+1.

Then, m ≤

= L1 · L1 − lh−=01 s∗h(L1 · L1 − Lrh · L1) log |φ′(0)| − τ(b;e)

l h=0 s∗hLrk · L1

. (7.6.6)

log |φ′(0)| − τ(b;e)

Remark 7.6.7. The special assumptions about the linear system (7.6.5) having a unique solution with nonnegative components appears to hold in practice. We do not know if it is a general feature. The heuristic behind this particular choice of sh = s∗h is to emulate the Euler–Lagrange stationary action principle on our upper bound (7.6.2). Namely, we compute the d/dsh derivatives of that upper bound,

(L′ · Lrk − L′ · Lrk−1

l

)2 log rk − log rk−1

2mL′ · L1 − mL′ · L′ −

k=1

and set these derivatives to 0. △

- Example 7.6.8. Let us revisit now the first case in Example 7.4.6: l = 1,r0 = e−1/2, and 14 putative functions for Theorem A. We have


C := L1 · L1 = 11.844... B := L1 · Le−1/2 = 10.573...

A := Le−1/2 · Le−1/2 = 8.3717.... Now the point of the improvement over the previous bound is that

2L1 · Le−1/2 &gt; L1 · L1 + Le−1/2 · Le−1/2. We calculate

s0(B − A) + s1(C − B) log r1 − log r0

= 2(s0(B − A) + s1(C − B)) &gt; 2(C − B) = α1, whence

β1 =

1 m

β1(s∗0,s∗1) &gt; α1/m. The new convexity saving is by s

s∗0 =

∗ 0(C−B)

1(C−B)/m

log|φ′(0)|−τ(b;e) &gt; α

log|φ′(0)|−τ(b;e), where the latter was the previous convexity saving in Example 7.4.6. Explicitly, we find s∗0 and s∗1 as the solution of the two linear equations

2 m

2 m

(s0(B − A) + s1(C − B)). The solution is

(s0(B − A) + s1(C − B)), s1 = 1 −

s0 =

C − B m/2 + (A + C − 2B)

s∗0 =

= 0.20936...

resulting in the following improvement convexity saving over Example 7.4.6 (compare with equation (7.4.7)):

s∗0(C − B) log |φ′(0)| − τ(b;e)

= 0.31426...(&gt; 0.27243...). In other words, the refined holonomy bound on m is here

13.99303... − 0.31426... = 13.678..., (7.6.9)

giving a still more comfortable numerical margin for the ultimate contradiction to m = 14. (A similar but more complicated computation with four radii instead of two would also yield a slight improvement on equation (7.4.8) in Example 7.4.6.)

△

At this point, a reader primarily interested in the proof of Theorems A and C can skip directly ahead to § 9 on a first reading.

- 7.7. On bypassing the Kolchin–Shidlovsky type theorems from § 3.2. At least for our specific and qualitative applications in the present paper, it is technically possible to avoid all recourse to the — fairly technical — zero estimates we collected in § 3.2. As the general case of our abstract holonomy bounds seems somewhat awkward to approach in its full generality31 without using the functional bad approximability theorems, while on the other hand the Shidlovsky (or Chudnovsky–Osgood) type of input is a golden standard in the subject which furthermore and more importantly — turns out indispensable for all quantitative refinements in our method to deriving actual Diophantine inequalities on the bad approximability of a period vector by an integer vector, we limit ourselves here to only a few brief indications on how one could technically avoid the appeal to § 3.2 or the purpose of proving certain relaxed versions of our holonomy bounds, still sufficient for all our present applications in this paper.


We recall that for all the proofs in this section, we have made the assumption that 0 = u0 ≤ u1 ≤ ··· ≤ ur &lt; ur+1 = m in the denominators form (6.0.3), as permutation on the columns of b does not change the assumption on fi.

- 7.7.1. Discussion for Theorem 7.0.1. We sketch a proof of (7.0.3) that bypasses § 3.2


under assuming the stronger positivity condition log |φ′(0)| &gt; σm+max(ei) in place of (7.0.2). In our application to Theorem A, and to at least some weaker form (i.e., with 10−6 replaced by a smaller explicit positive number) of Theorem C, this condition is satisfied since log |φ′(0)| = log 256 · 54483394535355866080000000008658833407565631122430056127 &gt; 5.08 &gt; 4 + 1 = σm + maxmi=1(ei) in § A.5.

Let h∞(ψD(n)),hfin(ψD(n)) denote the main terms in the bounds on the archimedean, resp. finite evaluation heights h∞(ψD(n)),hfin(ψD(n)) that we proved in (7.3.9), resp. (7.3.11),

(7.3.12), and (7.3.13); in hfin, we take the optimal parameters choices yh := bhuh that we used at the end of our proof. Thus the global evaluation height has an

upper bound with main term h(ψD(n)) = h∞(ψD(n)) + hfin(ψD(n)) given by

r

− nlog |φ′(0)| + D O(1) · O(1) +

bh max{n,uhD}

(7.7.2)

h=1

+ nχ[0,ξ](n/D) max

ei Jξ(n/D),

1≤i≤m

where ξ ∈ [0,m] is our cutoff parameter from the definition of τ♯ in our estimates, and we set for s ≥ 1

  +

 1

⌊(s−1)/ max(1,ξ)⌋

+

ξ s

1 ⌊(s + (ξ − 1)+)/max(1,ξ)⌋

−

1/j

;

Jξ(s) :=

s

j=1

and for s &lt; 1,

+

ξ s

Jξ(s) := 1 −

### .

31We do not have such a proof.

### By our proof, we only need to show that

mD−1

h(ψD(n)) ≤

h(ψD(n)) + o(D2).

n=0

n∈VD

To this end, it is sufficient to show that for n ≥ mD, we have h(ψD(n)) ≤ min

′)

h(ψ(n

D ) + o(D). (7.7.3)

0≤n′&lt;mD

We observe Jξ(s) is a continuous function in s which is piecewise smooth on the intervals of the form (kξ + 1,(k + 1)ξ),((k + 1)ξ,(k + 1)ξ + 1), where k ∈ N. Moreover

k

1 s2

Jξ′(s) = −

1/j ≤ 0

j=1

on s ∈ (kξ + 1,(k + 1)ξ), and

 −ξ +

  ≤ ξ/s2

k

1 s2

Jξ′(s) = −

1/j

j=1

on s ∈ ((k + 1)ξ,(k + 1)ξ + 1). Moreover, Jξ(s) = 0 for s ∈ (0,min{1,ξ}]. Hence Jξ(s) + ξ/s is a decreasing function of s ∈ R&gt;0, and in particular, its [ξ,∞) maximum is taken at s = ξ, with value 1. We analyze the function

F(s) := −s log |φ′(0)| − σm − (maxm

ei)Jξ(s) .

i=1

It is continuous on s ∈ R&gt;0 and piecewise smooth on the intervals of the form (kξ + 1,(k + 1)ξ),((k + 1)ξ,(k + 1)ξ + 1). For s ≥ ξ, in each of those intervals,

F′(s) = − log |φ′(0)| − σm − max

1≤i≤m

(ei) sJ′(s)

ei Jξ(s) + max

1≤i≤m

≤ − log |φ′(0)| − σm − max

ei Jξ(s) + max

1≤i≤m

1≤i≤m

ei ξ/s

≤ −log |φ′(0)| + σm + max

ei &lt; 0. Note that since uh &lt; m and ξ ≤ m, we have for n ≥ mD: h(ψD(n)) = −nlog |φ′(0)| + D O(1) · O(1) + σmn + n max

1≤i≤m

ei Jξ(n/D).

1≤i≤m

Our discussion then shows that h(ψD(n)) is a decreasing function in n on the

requisite range n ≥ mD. In fact, the same argument applies to see that h(ψD(n)) is a decreasing function on the whole n ∈ N. More precisely, for n/D ≥ ξ and

n/D ∈ [uh,uh+1], we have

r

h

h(ψD(n)) = − nlog |φ′(0)| + D O(1) · O(1) +

ukbk +

bk n

(7.7.4)

k=h+1

k=1

+ n max

ei Jξ(n/D).

1≤i≤m

Since hk=1 bk ≤ σm, the same argument as above shows that

h

bk − (maxm

Fh(s) := −s log |φ′(0)| −

ei)Jξ(s)

i=1

k=1

has negative derivative and hence h(ψD(n)) is a decreasing function in n. For n/D &lt; ξ and n/D ∈ [uh,uh+1], we have

r

h

h(ψD(n)) = −nlog |φ′(0)| + D O(1) · O(1) +

ukbk +

bk n.

k=h+1

k=1

Since hk=1 bk ≤ σm &lt; log |φ′(0)|, we conclude that h(ψD(n)) is a decreasing function.

Thus we obtain (7.7.3), giving a proof of Theorem 7.0.1 free of appeal to the Shidlovsky type theorems from § 3.2, but under the stronger assumption that log |φ′(0)| &gt; σm + maxmi=1(ei). In particular, in a manner free of any of the references in § 3, these remarks already suffice for proving Theorem 2.5.1 except for the clause that |φ′(0)| &gt; emax(σ

m,τ(b)) can be relaxed to |φ′(0)| &gt; eσ

when the fi are

m

- a priori supposed holonomic.


- 7.7.5. Discussion for the e = 0 case of Theorem 7.1.6. As the behavior of the


function Jξ is the main obstacle to devising a clean proof of our general holonomy bounds not relying on functional bad approximability theorems for holonomic functions, and since we do not logically need an alternative proof for any of our applications, we are content (still in the context of explaining how to bypass § 3.2) for

- Theorem 7.1.6 with demonstrating how to handle the case e = 0 and under the seemingly mild extra condition that


 

 

(0)| − hj=1(k) bj − rj=h(k)+1 ujbj log |φ′(0)| − σm

L · L − Lrk · L + αk log |φ′r

k

m ≥ max

,





0≤k≤l

(7.7.6) where, for a given k, we pick the h(k) with αk ∈ [uh(k),uh(k)+1), and we recall the convention α0 = 0. In other words, we will show without appealing to § 3.2 that when e = 0 and under the conditions of Theorem 7.1.6, at least one of the dimension bounds (7.1.8) or

 

 

(0)| − hj=1(k) bj − rj=h(k)+1 ujbj log |φ′(0)| − σm

L · L − Lrk · L + αk log |φ′r

k

- m ≤ max 0≤k≤l




(7.7.7) is in place. In practice, we have always found that the inequality (7.7.7) is already implied by the contrapositive of the condition inequality (7.1.8), in which case the conclusion (7.1.8) certainly follows.

For n/D ∈ [αk,αk+1]∩[uh,uh+1] (here h does not need to be h(k) defined above), the proof of Theorem 7.1.6 shows that

h(ψD(n)) = −nlog |φ′(0)| − nlog rk + D(L · Lr) + n

h

bj + D

j=1

r

ujbj, (7.7.8)

j=h+1

which, if viewed as a piecewise linear function in s = n/D, is continuous on s ∈ [0,∞). The local minima can only occur at points of the form s = αk, or over a

line segment of slope 0. But for n/D ≥ m we use as archimedean height evaluation bound

h(ψD(n)) = −nlog |φ′(0)| + D(L · L) + nσm, which decreases monotonically in s = n/D. Now to show (7.7.3), which as in (7.7.1) suffices to bypass the appeal to § 3.2 in our analysis in § 7.4, it is enough to check that

h(ψD(mD)) ≤ min

h(ψD(αkD));

0≤k≤l

here as αkD might not be an integer, by a slight abuse of notation, h(ψD(αkD)) means replacing n in (7.7.8) by αkD. This unfolds to the definition of the condition (7.7.6).

- 7.7.9. Discussion for Theorem 7.1.13. Under the conditions


ξ &gt; u1 ≥ 1, b1 &gt; log R ≥ 0, log |φ′(0)| &gt; σm + max

ei, Γ(log R,r,λ,µ) ≥ u1 log R,

1≤i≤m

(7.7.10)

we show independently of § 3.2 that at least one of the dimension bounds (7.1.14) or

T(φ;r,λ,µ) − rj=1 ujbj log |φ′(0)| − σm − (max1≤i≤m ei)Jξ(m)

m ≤

(7.7.11)

is in place. In the practical situations of many applications, usually (7.7.11) is expected to be a smaller bound than (7.1.14). This applies for example to our proof of Theorem A via Example 7.5.9, where the conditions (7.7.10) are met, and the right-hand side of (7.7.11) is negative, whereas the holonomy bound of (7.1.14) is at ∼ 13.8527.

Let h∞(ψD(n)) and hfin(ψD(n)) denote the respective main terms of our bounds

on h(ψD(n)), given in (7.5.5), (7.5.4), and (7.5.6) (for the archimedean estimates), and (7.3.13) and (7.3.11) (for the finite estimates), according to the various cases

in dependence on n/D. In these notations we have h(ψD(n)) continuous in s := n/D, and hence again we only need to ensure (7.7.3).

In the case at hand, our assumptions imply m ≥ max{χ1,ξ,u1,...,ur}. For

- n ≥ mD, we derive for the left-hand side of (7.7.3):


h(ψD(n)) = −n log |φ′(0)| − σm − max

ei Jξ(n/D) + DT(r,λ,µ).

1≤i≤m

By the same analysis as in § 7.7.1, we derive that h(ψD(n)) is a decreasing function of n in the range n ≥ max{ξ,χ1}D; therefore for n ≥ mD, we have

h(ψD(n)) ≤ min

h(ψD(n)).

max{ξ,χ1}D≤n′&lt;mD

It remains to consider the range n′ &lt; max{ξ,χ1}D. If ξ &gt; χ1, then for s′ := n′/D ∈ [χ1,ξ] ∩ [uh,uh+1], we have

 log |φ′(0)| −

  + D

 T(r,λ,µ) +

 ,

h

r

h(ψD(n)) = −n′

bj

ujbj

j=1

j=h+1

and therefore h(ψD(n)) is a decreasing function in s′ in the range [χ1,ξ]; continuity the gives

h(ψD(n)) ≤ min

h(ψD(n)).

χ1D≤n′&lt;mD

Next we take up the range ξ ≤ s′ &lt; χ1. Here we have for s′ ∈ [uh,uh+1],

 −log R +

 

h

′)

h(ψ(n

D ) =n′

bj + max

ei Jξ(n/D)

1≤i≤m

j=1

 Γ(log R,r,λ,µ) +

 .

r

+ D

ujbj

j=h+1

′)

Since u1 &lt; ξ, we have h ≥ 1 for these n′ and then h(ψ(n

D ) is an increasing function of s′ due to our assumption log R &lt; b1 (while, by definition, Jξ ≥ 0).

We continue: for u1 ≤ s′ &lt; min{ξ,χ1} (if u1 &gt; χ1, then this set is empty and move on to the next case below), we have (the h in the formula may vary depending on s′ as above)

 Γ(log R,r,λ,µ) +

 ,

r

h

′)

h(ψ(n

D ) = n′(−log R +

ujbj

bj) + D

j=1

j=h+1

also an increasing function of s′. For χ0 ≤ s′ &lt; min{u1,χ1},

 Γ(log R,r,λ,µ) +

 ,

r

′)

h(ψ(n

D ) = −n′ · log R + D

ujbj

j=1

is a decreasing function of s′ due to our assumption log R ≥ 0. Finally, for 0 ≤ s′ &lt; χ0, we have

 −λ(s′)r − µs′ +

 .

r

′)

h(ψ(n

D ) = D

ujbj

j=1

′)

Recall that λ &gt; 0. If µ &gt; 0, then h(ψ(n

D ) is a decreasing function. If µ ≤ 0, the critical point s0 satisfies that

1/(r−1)

1/(r−1)

s0 = −µ rλ

log R − µ rλ

≤

= χ0,

′)

under our assumed conditions; therefore h(ψ(n

D ) is an increasing function on [0,s0] and a decreasing function on [s0,χ0].

The above discussion shows that min

h(ψD(n)) = min{h(ψD(0)),h(ψD(u1D)),h(ψD(mD))}. Since

0≤n′≤mD

 Γ(log R,r,λ,µ) +

 ,

r

r

h(ψD(0)) = D

ujbj, h(ψD(u1D)) = −u1D log R + D

ujbj

j=1

j=1

we have h(ψD(0)) ≤ h(ψD(u1D)) due to the assumption Γ(log R,r,λ,µ) ≥ u1 log R. In upshot, the requisite inequality

′)

h(ψD(mD)) ≤ min

h(ψ(n

D )

0≤n′&lt;mD

boils down to securing that h(ψD(mD)) ≤ D rj=1 ujbj, which is equivalent to m ≥

T(r,λ,µ) − rj=1 ujbj log |φ′(0)| − σm − (max1≤i≤m ei)Jξ(m)

.

In other words, we have either proved (7.7.3) and hence (7.1.14) holds, or else (7.7.11) holds.

8. The finer holonomy bound with the Bost–Charles integral

This section combines the measure concentration input of § 6 with the Bost– Charles refinements of § 7 to give the most accurate general holonomy bound of all the theorems worked out in our paper. The added strengthening turns out to be zero for the particular applications to Theorems A and C, and the theorem becomes somewhat complicated to state, nevertheless we hope that the principle of the abstract refinement could be useful in future applications of our holonomy bounds.

The theoretical improvement from adding high-dimensional methods to the Bost– Charles calculus is, as far as we were able to tell in the framework of § 2, reflected only in the denominator term τ(b;e). It is inevitable to ask which of the growth integrals in § 6 versus § 7 is the smaller. In § 8.1, we present a proof by Fedor Nazarov that the Bost–Charles integral is strictly better than the rearrangement integral. This, in particular, implies that Theorem 7.6.4 is more precise than Theorem 6.0.2, granting our heuristic Remark 7.6.7, and at least as far as the stated denominator is concerned in the latter theorem. (Remark 6.6.15 indicates that the multidimensional proof in § 6 can go further than § 7 in the general denominator aspect, and at least as far as our choice of treatment in the present section § 8.) Remark 8.1.17 further down in this section suggests that the difference in the archimedean growth terms is usually very small, implying that little is to be lost from working with the rearrangement integrals. For purposes of sampling and testing the holonomy bounds with different maps φ, the latter integrals have the practical advantage to allow for faster and more reliable numerical computations.

We now proceed to formulating our unifying theorem. The following sums up the sharpest32 of all the holonomy bounds we prove in this paper.

- Theorem 8.0.1. We relax all assumptions on the denominators in Theorem 6.0.2,


and allow for an arbitrary denominators matrix b ∈ Mm×r (R≥0) with nonnegative coefficients. Define

1 d

τ♭♭(b) := limsup ϵ→0,ε→0

limsup

DenN(b,ϵ,d,ε) ,

limsup

N→∞

d→∞

(8.0.2)

2 N k∈N

#{(j,h) : k ≤ bi

j,h · nj},

DenN(b,ϵ,d,ε) :=

max

n∈Pεd(N),i∈Vmd (ϵ)

&gt;0

where (j,h) runs through {1,...,d} × {1,...,r}, the set Vmd(ϵ) ⊂ {1,...,m}d is defined as

Vmd(ϵ) := i ∈ {1,...,m}d : ∀i0 ∈ {1,...,m}, d/m − ϵd &lt; #{1 ≤ j ≤ d | ij = i0} &lt; d/m + ϵd ,

32Possibly up to considering other φ in addition to φr, as in Theorems 6.0.2 or 7.1.13. Such variations are straightforward to incorporate as well, but we refrain from doing this here.

and Pεd(N) ⊂ [0,N]d ∩ Zd denotes the subset of those n for which the normalized ([0,1),µLebesgue) discrepancy of {ni/N}di=1 is ≤ ε.

r

Assume either that log |φ′(0)| &gt; max

bi,h,τ♭♭(b) + τ♯(e) , or that log φ′(0) &gt;,τ♭♭(b) + τ♯(e) and all fi are holonomic.

max

1≤i≤m

h=1

Then we have

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − (τ♭♭(b) + τ♯(e))

m ≤ T2

. (8.0.3) Further, for any subradii sequences 1 = rl &gt; rl−1 &gt; ··· &gt; r0 &gt; 0 as in Theorem 7.1.6 and using the Bost–Charles characteristic T of Definition 7.1.2, we have

( T(rk,φ)− T(rk−1,φ))2 log rk−log rk−1

log |φ(z) − φ(w)|µHaar(z)µHaar(w) − m1 lk=1

2

m ≤ T

. (8.0.4)

log |φ′(0)| − (τ♭♭(b) + τ♯(e))

Moreover, if the s∗h for the given {rk} are defined as in Theorem 7.6.4 then we have

log |φ(z) − φ(w)|µHaar(z)µHaar(w) − lh−=01 s∗h · ( T(1,φ) − T(rh,φ)) log |φ′(0)| − (τ♭♭(b) + τ♯(e))

m ≤ T2

. (8.0.5)

- Remark 8.0.6. We observe that τ♭♭(b) ∈ [0,∞) by definition. More precisely, we


have the trivial bound τ♭♭(b) ≤ rh=1 maxmi=1{bi,h}.

For the denominator matrices b of the form considered throughout §§ 6–7, we have τ♭♭(b) = τ♭(b). Indeed, writing t for the continuous limit of the discrete variable k/N, we have in the setup of Theorem 6.0.2 τ♭♭(b) bounded above by

r

- h=1

limsup

ϵ,ε→0

limsup

d→∞

 



1 d

limsup

N→∞

 



2 N k∈N

&gt;0

max

n∈Pεd(N),i∈Vmd (ϵ)

#{(j,h) : k ≤ bi

j,h · nj}

 



 



≤ 2

r

h=1

bh

0

min{1 − uh/m,1 − t/bh}dt =

r

h=1

bh −

bhu2h m2

= τ♭(b),

where the inequality stems from the observation that the restriction to the balanced i (meaning: each i0 ∈ {1,...,m} occurs with the same asymptotic frequency 1/m) supplies the upper bound constraint 1 − uh/m in the integrand on the second line, while the restriction to the balanced n (meaning: the components set {nj} takes asymptotically the uniform distribution on [0,N]) supplies the upper bound constraint 1 − t/bh in that integrand. Moreover, equalities are reached in the case where both n and i are arranged in non-decreasing order: n1 ≤ ··· ≤ nd and

- i1 ≤ ··· ≤ id. This proves that τ♭♭(b) = τ♭(b) under the standing assumptions throughout § 6 and § 7. (See also Lemma 6.6.7 and Remark 6.6.14.) △


- Example 8.0.7. Here is a simple example to illustrate that, for a given b, if one lets b′ range over all arrays which dominate b′ ≥ b coefficient-wise and which additionally meet the constraints of Theorem 6.0.2, the inequality in τ♭♭(b) ≤ τ♭(b′) can be strict.


Consider b = [0,1,2]t. In order to use τ♭, the optimal choice of b′ is to take

- b′ = [0,2,2]t and we have τ♭(b′) = 169 . On the other hand, we have τ♭♭(b) = 35 = 159 .


Indeed, writing t := k/N, we have:

τ♭♭(b) = 2

2/3

- 2

- 3


dt +

0

1

2/3

1 3

1 − t +

dt +

4/3

1 3

dt +

1

2

4/3

t 2

1 −

dt .

This is to be compared with τ♭(b′) = 2

2

2 3

t 2

,1 −

min

dt.

0

To explain the difference between two formulas, we notice that in the range t ∈ [2/3,4/3], for every n to be considered in the definition of τ♭♭(b), there are at most (max{0,1 − t} + o(1))d among the nj with ij = 2 (corresponding to b2,1 = 1) to contribute to {(j,1) | k ≤ n}, and there are at most (1/3 + o(1))d among the nj with ij = 3 (corresponding to b3,1 = 2) to contribute to {(j,1) | k ≤ 2n} and both bounds can be reached with suitable choice of n. △

- 8.1. Comparison of the Bost–Charles and the Rearrangement integrals. This section, due entirely to Fedor Nazarov, treats the clean comparison of the two integrals — beneath the empirical observation that they are practically the same in the situations we encounter in § A, as well as in practice for most of the multivalent cases. This theorem strictly speaking is not used for any of our proofs in the paper, and hence it can be omitted on a first (and on a second) reading.


Basic Remark 8.1.1. As the considerations that follow rely on the potential theory in the plane, consider first the easier situation on the simplest of all the Lie groups: the circle T. The integrable function G(z) := log |1−1z|, G : T → R ∪ {∞} has the nonnegative Fourier coefficients

 

- 0, if n = 0;
- 1

- 2|n|


1 |1 − z|

G(z)z−n µHaar(z) =

z−n log

G(n) :=

µHaar(z) =

, if n ̸= 0.



T

T

(8.1.2) By the general Bochner theorem, the positivity of the Fourier transform implies that G(z) is a positive-definite function on the locally compact abelian group T: that is, T

G(zw−1)ν(z)ν(w) ≥ 0 for all reasonable signed measures ν on T. Reasonable here may be taken to mean ν = ν+ − ν− with finite positive measures ν± satisfying T Gν± &lt; ∞. For any such signed measure ν, this computation shows more precisely that

2

1 |z − w|

I(ν) :=

log

ν(z)ν(w)

T2

(8.1.3)

| ν(n)|2 2|n|

1 |1 − zw−1|

≥ 0,

=

log

ν(z)ν(w) =

T2

n∈Z∖{0}

where manifestly the equality holds if and only if the Fourier transform ν is a scalar multiple of the Dirac mass at 0 ∈ T = Z, and that in turn is the case if and only if ν is a scalar multiple of the Haar measure µHaar. This reflects the basic potential theory on the circle.

On the circle |z| = R of arbitrary radius, the left-hand side of (8.1.3) scales by the additive summand (log R) ν 2, and so whereas for R &gt; 1 the inequality (8.1.3) is false for arbitrary measures ν supported by that circle, it continues to be in place for the measures that are balanced in the sense that ν = ν(C) = 0. As the

logarithmic kernel is also invariant under additive translations, the latter remark continues to hold for balanced measures carried by any circle in C. △

As we review next, the positivity of the energy integral is a completely general fact about balanced measures on C.

- 8.1.4. The energy principle. In the Newtonian gravitational field created by a point mass at the origin 0 ∈ Rn, the potential energy function U : Rn ∖ {0} → R is determined by the distributional Laplace equation


n

∂2U ∂x2i

= −δ0,

∆U :=

i=1

namely as the fundamental solution U := Un2 of that equation, where more generally it is useful to consider the Riesz potential [Rie38] defined by

 

Γ n2 2πn2

1 ∥x∥

, for n = α; Γ n−2α

log

Unα(x) :=

(8.1.5)

1 ∥x∥n−α



, for n &gt; α &gt; 0.

2αΓ α2 πn2

Here, ∥x∥ := ni=1 x2i is the Euclidean distance function in Rn. The gravitational potential U = Un2 is rotationally invariant and defines a kernel function k(x,y) := Un2(x − y), which by definition is furthermore translationally invariant. For n &gt; 2 this kernel is also positive-definite, by the fundamental formula of Frostman and Marcel Riesz [Rie38, § I.3], which generalizes the Dirichlet energy integral

- 1

- 2 ∥∇F∥2 dvol, and is tantamount to the computation [Den50, Sch66, Lan72, NS91] of the distributional Fourier transform of Un2:


Un2(x − y)ν(x)ν(y)

I(ν) :=

k(x,y)ν(x)ν(y) =

Rn×Rn

Rn×Rn

(8.1.6)

Un1 ∗ ν 2 µLebesgue.

=

Rn

This is the spatial analogue of the energy formula (8.1.3) for the circle. To be more precise, this formula gives the strict positivity I(ν) &gt; 0 of the energy of any nonzero compactly supported signed measure ν = ν+ − ν− on Rn expressible

- as the difference of two finite positive Borel measures ν+,ν− of finite energies I(ν+),I(ν−) &lt; ∞. For the logarithmic kernel (the case n = 2, whose proper physical interpretation is rather in electrostatics on a plate), Riesz observed [Rie38, § I.4] that the analogy becomes almost perfect upon additionally requiring the signed measure ν to be balanced: ν(R2) = 0. The energy principle states that for balanced signed measures subject to the above regularity conditions (with the balancing condition being only required in the case n = 2), the energy I(ν) ≥ 0 is nonnegative, and equality holds if and only if ν = 0. This refines the uniqueness theorem for the equilibrium probability measure of a compact. The n = 2 case, which is the one of relevance to us, is treated in detail in [Hil62, Theorem 16.4.2].


- 8.1.7. Fuglede’s inequality. For completeness, we summarize the more general situation due to Fuglede [Fug60] for non-balanced measures. This is a different generalization of the n = 2 case, this time to the logarithmic kernel


Γ(n/2) 2πn/2

1 ∥x − y∥

k(x,y) := Unn(x − y) =

log

on Rn. For this kernel, the analog of the energy formula (8.1.6) for the case of the balanced measures is also due to Riesz [Rie38, § I.4]:

2

Unn/2 ∗ ν

µLebesgue ≥ 0, and more generally, Fuglede [Fug60, § 4] proves the sharp energy lower bound I(ν) ≥ log

ν = 0 =⇒ I(ν) =

Rn

Rn

2

an R ·

ν

(8.1.8)

Rn

for all signed measures ν on Rn expressible as ν = ν+ − ν− with ν± finite positive measures of convergent energy integrals I(ν±) &lt; ∞ and having supp(ν) ⊆ {∥x∥ ≤ R}, and with the optimal constant an being precisely

 

- 1

- 2


1 n − 4

1 n − 2

+ ... +

+

, for n even; exp

exp

an :=

1 n − 4

1 n − 2 − log 2 , for n odd.

1 1



+ ... +

+

The cases a1 = 1/2 and a2 = 0 (for the case n = 2 of relevance to us) are already in de la Vallee-Poussin [dlVP49, § 47]. In any case, (8.1.8) certainly implies the requisite positivity I(ν) ≥ 0 for all (reasonable) balanced measures, and more generally, for all measures supported by a sufficiently small ball.

- 8.1.9. Michelli’s criterion for positive-definite kernels. A different generalization, for which we refer to [Mat97] and the references there, admits an arbitrary kernel of the form k(x,y) = U (∥x − y∥), where U(t) ∈ C∞ (R&gt;0) obeys (−1)n dt d n U(t) ≥ 0 for all n ≥ n0, and now the additional (“balancing”) constraints on the compactly

supported signed measure ν = ν+−ν− with I(ν±) &lt; ∞ on Rd being R

d

xm ν(x) = 0 for all m ∈ Nd with |m| &lt; n0. The condition on U(t) is equivalent to the existence of an integral representation for dt d n0 U(t) = 0 ∞ e−tu dα(t) as a Laplace–Stieltjes transform of a positive Borel measure dα on R&gt;0.

- 8.1.10. Intersection pairing and signature. Another way of informally summarizing this discussion33 is to say that the infinite-dimensional quadratic form


⟨µ,ν⟩ :=

k(x,y)µ(x)ν(y)

Rn×Rn

has one ‘−’ sign on the space of reasonable (non-balanced) signed measures on Rn. For the case n = 2 of relevance to the rest of § 8.1, it could be interesting to know if a more precise connection could be drawn to the arithmetic Hodge index formula in Arakelov theory and the computations in [BC22, § 5] that led to the Bost–Charles double integral. Is there a proof of Nazarov’s inequality (Proposition 8.1.13 below) that works directly into the arithmetic intersection theory framework of [BC22]? A basic remark in the algebraic model is that for any two line bundles L,M on a polarized normal projective algebraic surface, if (L.L) = (M.M) and deg L = deg M, then (L.L) ≤ (L.M) following from the Hodge index theorem for the line bundle L ⊗ M−1.

33This is taking n0 := 1 in § 8.1.9 if we are to include the more general kernels k(x, y) there. For arithmetic geometry, the case of relevance is n = 2 and the kernel k(z, w) = − log |z − w|.

- 8.1.11. Nazarov’s inequality. Consider now the case n = 2 as the complex plane


R2 ∼= C. Then the rotation group is realized by the unitary transformations ta : z  → az, indexed by the circle points a ∈ T, and our rotationally-invariant, positive-

definite kernel is given by k(z,w) = 21π log |z−1w| on the C-linear space of balanced signed measures on C with the regularity conditions we described. We consider a non-constant continuous function φ : T → C, and for any a ∈ T we apply the energy principle I(ν) ≥ 0 to the balanced signed measure ν = νa := φ∗(µHaar) − t∗aφ∗(µHaar). As the kernel k(z,w) is symmetric and rotationally invariant, the resulting inequality rewrites as

log |φ(z) − φ(w)|µHaar(z)µHaar(w) ≤

log |aφ(z) − φ(w)|µHaar(z)µHaar(w),

T2

T2

(8.1.12) for any a ∈ T, and with equality holding if and only if νa = 0. Integrating over a ∈ T we get:

Proposition 8.1.13 (Nazarov). For any continuous function φ : T → C,

log |φ(z) − φ(w)|µHaar(z)µHaar(w) ≤

T2

=

log max(|φ(z)|,|φ(w)|) µHaar(z)µHaar(w)

T2

1

2t · (log |φ(e2πit)|)∗ dt,

0

where g∗ denotes the increasing rearrangement (2.4.1) of a continuous function (0,1) → R. Furthermore, equality holds if and only if φ(z) = czm for some c ∈ C and m ∈ Z.

Proof. Using the Poisson formula

log |ax − y|µHaar(a) = log max(|x|,|y|)

T

in the termwise integration T I(νa)µHaar(a) ≥ 0 of (8.1.12). The equality requires νa = 0 for almost all a ∈ T, hence that φ∗(µHaar) is rotationally-invariant, and hence that the supporting loop φ(T) ⊂ C is rotationally-invariant and therefore a centered circle, and that φ∗(µHaar) is a scalar multiple of the Haar measure of that circle. □

In particular, we get a clean proof that the Bost–Charles integral is always strictly majorized by the doubled Nevanlinna characteristic that we have in [CDT24] (and not merely by the slightly larger doubled Ahlfors–Shimizu characteristic

log 1 + |φ|2 µHaar

T

noted in [BC22, Prop. 5.4.5], which is a more basic estimate following simply by the trivial pointwise inequality |x − y|2 ≤ (1 + |x|2)(1 + |y|2)):

Corollary 8.1.14. Every continuous function φ : T → C satisfies

log+ |φ|µHaar.

log |φ(z) − φ(w)|µHaar(z)µHaar(w) ≤ 2

T2

T

Figure 8.1.15. The plots of the Rearrangement (in solid) and the Bost–Charles integrals (dashed) for the bivalent function φr(z) = (rz)−(rz)2. Above them (dotted), the plot of 2 T log+ |φr|µHaar.

- Example 8.1.16. Consider the function φr(z) := rz − (rz)2 with the varying radius r. For r ≥ 1, the Bost–Charles integral amounts to


r 1 − rz

log+

log |φr(z) − φr(w)|µHaar(z)µHaar(w) = 2log r +

µHaar(z)

T2

T

1 πr

1 72πr2

= 2log r +

+

+ ....

In comparison, a computation reveals the rearrangement integral as the explicit function

1

- 1

- 2π2


2t · (log |φr(e2πit)|)∗ dt = 2log r+

8Li3 (1/r) − Li3 1/r2

0

4 π2r

4 27πr2

= 2log r +

+

+ ....

The comparison is pretty tight for most values of r, as illustrated by Figure 8.1.15. In contrast, the Nevanlinna characteristic upper bound by

log+ |φr|µHaar = 2

log+ |z − z2|µHaar(z)

2

|z|=r

T

√5 + 1 2

= 4log r when r ≥

is quite crude. △

- Remark 8.1.17. The asymptotic equivalence of the two growth characteristic integrals at a “big” radius |z| = r (as observed in Example 8.1.16 and Figure 8.1.15) seems to be a fairly general feature that reflects the near-rotational invariance of


the φ∗ pushforward of the uniform measure µHaar of the expanding circle |z| = r, considering the proof of Proposition 8.1.13 via the slice-by-slice inequality (8.1.12). An example “in action” is in our proof of Theorem C in § 14.5. In this situation, the

Bost–Charles integral (A.6.1) compares with the rearrangement integral (A.6.3) as follows:

9.963 ∼

log |φ(z) − φ(w)|µHaar(z,w) ≤

T2

1

2t · (log |φ(e2πit)|)∗ dt ∼ 9.972,

0

an improvement on the order of merely a tenth of a percent. (In contrast, the Nevanlinna characteristic quantity 2T(φ) = 2 T log+ |φ|µHaar from (B.0.1) is in this case as big as ∼ 14.08.)

Another example of this kind can be seen by comparing the upper bounds occurring in the two proofs of Theorem A coming from Theorem 6.0.2 and Theorem 7.6.4 respectively. The proof via Theorem 6.0.2 (with two division points, see § 13) gives a bound in terms of rearrangement integrals of the form m &lt; 13.731. On the other hand, Theorem 7.6.4 gives a bound in terms of arithmetic intersection numbers which are expressible as integrals which are slight generalizations of the Bost–Charles integrals (see Lemma 7.4.5). With an analogous choice of division points, this leads to the bound m &lt; 13.679 (see Example 7.6.8, in particular Equation 7.6.9), an improvement of less than half a percent. This comparison is not literally an example of Proposition 8.1.13 because of the slightly modified forms of both the integrals and the bounds arising from the convexity argument. However, it accurately reflects the amount of improvement between the rearrangement integrals and Bost–Charles integrals that we observed numerically without convexity. △

- 8.2. Proof of Theorem 8.0.1. We firstly prove (8.0.4), which contains (8.0.3) as a special case. We will discuss at the end how to modify the proof to get (8.0.5).


For the following, we fix an ϵ &gt; 0 and the number of variables d. Only at the end of the proof we will let, firstly, d → ∞, followed by ϵ → 0. To compare to § 6 and (6.0.10), we remark that the bounds in Theorem 8.0.1 only have τ♭♭(b) in the denominator using a high dimensional equidistribution feature, while the other terms are the same as those in the one dimensional bounds in § 7. Therefore, to prove Theorem 8.0.1, we only need to incorporate the feature of a balanced index

i = (i1,...,id) in dj=1 fi

(xj), while we do not need an equidistributed degree k in xk as in § 6.2. This motivates the following choice for the Euclidean lattice to underlie our auxiliary evaluation module.

j

8.2.1. The Euclidean lattice. Consider the free Z-module ED :=

fi(x)Z[1/x1,...,1/xd]≤D, (8.2.2)

i∈Vmd (ϵ)

where we recall that Vmd(ϵ) ⊂ {1,...,m}d is defined (depending on the fixed small positive constant ϵ) as

Vmd(ϵ) = i ∈ {1,...,m}d : ∀i0 ∈ {1,...,m}, d/m − ϵd &lt; #{1 ≤ j ≤ d | ij = i0} &lt; d/m + ϵd ;

and, as usual, fi(x) := dj=1 fi

(xj). Here, Z[1/x1,...,1/xd]≤D denotes the free Z-module consisting of integer polynomials in 1/x1,...,1/xd, all of whose partial degrees — with respect to each 1/xj — are at most D.

j

By construction, rankED = (D + 1)d · #Vmd(ϵ). By Theorem 4.2.1 (actually, the weak law of large numbers suffices here), we have

#Vmd(ϵ) md

rankED mdDd

lim

= 1, thus lim

lim

= 1.

D→∞

d→∞

d→∞

In order to endow ED with the suitable norm, we consider the smooth projective arithmetic scheme X := (P1Z)d and the natural very ample line bundle L := ⊗dj=1pr∗j O(1) on X, where prj : X → P1Z denotes the projection onto the jth component. Then we can identify Γ(X,L⊗D) with Z[1/x1,...,1/xd]≤D, where xj := Yj/Zj is an affine coordinate of the j-th P1Z = ProjZ[Yj,Zj].

Recall that we are given a holomorphic map φ : (D,0) → (P1(C),0), where “0” can mean xj = 0 for each copy of P1C in XC. The Bost–Charles metric from § 7.3.1 is thus defined using φ on every factor pr∗j O(1). This induces a Hermitian line bundle structure L = (L,∥ · ∥L) on L, and in turn, as in § 7.3.3, a Euclidean lattice ΓL2 X,ν;L⊗D after we fix a smooth probability measure ν on (P1)d(C). The choice of ν is immaterial to the proof, since D → ∞ for the fixed ν and we only need to study the asymptotic leading order term given by the arithmetic Hilbert–Samuel formula for deg ΓL2 X,ν;L⊗D . For concreteness, we pick ν to be the smooth measure

√

d dz1 ∧ ··· ∧ dzd ∧ dz¯1 ∧ ··· ∧ dz¯d d j=1(1 + |zj|2)2

d

−1 2π

pr∗j ωFS =

ν :=

j=1

√

−1 2π

dz∧dz¯

(1+|z|2)2 being the Fubini–Study form on P1(C). Then, as in § 7.3.3, the Euclidean norm ∥ · ∥ on Γ X,L⊗D is defined by

with ωFS =

∥s∥2L ν. (8.2.3) Just as in § 7.3.3, we take the orthogonal direct sum (8.2.2) of the Euclidean

∥s∥ :=

X(C)

lattices

Z[1/x1,...,1/xd]≤D ∼= Γ(X,L⊗D) ⊂ Γ X,L⊗D R

induced from the above norm (8.2.3) on Γ X,L⊗D . We use ED = (ED,∥ · ∥) to denote this Euclidean lattice.

8.2.4. Arithmetic degree. The asymptotic calculation of the arithmetic degrees of direct images to SpecZ is the subject of the arithmetic Hilbert–Samuel formula:

Lemma 8.2.5. As D → ∞, we have the following asymptotics of arithmetic degrees:

d 2 O(1) · O(1) Dd+1 + o(Dd+1),

deg ΓL2 X,ν;L⊗D =

(8.2.6)

d#Vmd(ϵ) 2 O(1) · O(1) Dd+1 + o(Dd+1).

deg ED =

Proof. As Euclidean lattices, Γ(X,L⊗D) ∼= ⊗dj=1Γ P1Z,O(1)⊗D , where the norm on each factor Γ P1Z,O(1)⊗D is the L2-norm using the Hermitian line bundle

O(1) and the Fubini–Study form ωFS on P1(C). Therefore, by Lemma 7.2.7, we have

deg Γ X,L⊗D = d(D + 1)d−1 deg Γ P1Z,O(1)⊗D .

Now the first assertion follows from the arithmetic Hilbert–Samuel formula (7.3.4). The second assertion follows from the first one by (7.2.4)). □

- Remark 8.2.7. A proof of this calculation is also a consequence of the general arithmetic Hilbert–Samuel formula in Krull dimension d + 1. In [Zha95, Theorem 1.4], the Hilbert–Samuel formula is proven for an arithmetic variety of any dimension and an ample Hermitian line bundle with smooth metric of pointwise non-negative Chern form. Using the idea in [Bos99, §5] and [BC22, §§3–4], the same formula continues to hold for an ample line bundle with a Cb∆ Hermitian metric of pointwise non-negative Chern form over an arithmetic variety of any dimension. Thus we may also deduce Lemma 8.2.5 directly from the arithmetic Hilbert–Samuel formula for (X,L):


deg ΓL2 X,ν;L⊗D = Ld+1 (d + 1)!

Dd+1 + o(Dd+1).

Here, Ld+1 denotes the arithmetic self-intersection number c1(L)d+1.[X]. In our situation, we write L = ⊗dj=1pr∗j O(1), and expand the self-intersection number by multilinearity. The only nonzero terms come from crossing all but one of the pr∗j O(1) factors once and the remaining pr∗j O(1) factor twice. By the projection formula, that gives us

Ld+1 = d

d + 1 2

(d − 1)! O(1) · O(1) ,

and we recover Lemma 8.2.5 by this perspective also. △ 8.2.8. Evaluation filtration. Writing X := XQ, we can identify Spf Q x = X0, giving in particular elements

fi = fi(x) ∈ Γ( X0,O X

).

0

The space Γ X0,L⊗D of global sections of L⊗D| X

is then naturally identified with

0

Γ X0,L⊗D = x−DQ x =: FQ,

where x−DQ x denotes the Q-vector space generated by the xk with kj ≥ −D for all 1 ≤ j ≤ d. Thus fi Γ(X,L⊗D) ⊂ Γ( X0,L⊗D), and we have the injective evaluation map

ψD : ED → FQ, (Qi)i∈V d

m(ϵ)  →

fiQi,

i∈Vmd (ϵ)

where Qi ∈ Γ(X,L⊗D) and (Qi)i∈V d

m(ϵ) ∈ ED.

Similarly to § 3.1.3, we filter FQ using the total vanishing order and then the lexicographical ordering within every jet space:

FQ = FQ(0) ⊇ ··· ⊇ FQ(n) ⊇ ··· ,

where n ∈ Nd, and FQ(n) := SpanQ{xm : n ≺ m + D or n = m + D}. Here, the total order ≺ on Nd is defined in § 3.1.3, and for m = (mj)dj=1, we define m + D := (mj + D)dj=1. The ordering x1,...,xd of the variables used to define the lexicographical ordering is immaterial to the proof. In this ≺-filtering notation, since dj=1 x−j D ∈ Γ(X,L⊗D) is a generator of L⊗0 D, where we use L0 to denote the restriction of L to the Z-point x = 0, we observe that the x = 0 vanishing order ord0(g(x)) of a g(x) ∈ FQ = Γ( X0,L⊗D) (as a regular section of L⊗D| X

, not as a Laurent series in x−DQ x ) is at least n if and only if g(x) ∈ FQ(0,...,0,n). We also observe that g(x) ∈ FQ(n) if and only if either ord0(g(x)) &gt; |n| or else ord0(g(x)) = |n| and the lowest lexicographical order term in the homogenous degree |n| part in g has an exponent vector m such that n ≺ m. (If here one prefers to think of g as a Laurent series in x−DQ x rather than as a section of L⊗D| X

0

, one would have to shift all exponent vectors n to n − D in these statements.)

0

As in § 3.1.3, we use n+ to denote the successor of n under the total order ≺. The graded piece FQ(n)/F(n

+)

Q is a one dimensional Q-vector space generated by the image of xn−D under the quotient map. The Euclidean lattice structure on FQ(n)/F(n

+)

Q is given by the free rank one Z-module generated by the image of xn−D and the Euclidean norm with ∥xn−D∥ = 1. Note that these Euclidean lattice structures on graded piece are all induced from the free Z-module F = x−D Z x and with the Euclidean norm that has {xm}m∈Zd≥−D for an orthonormal basis.

Let ED(n) := ψD−1 FQ(n) ∩ ED denote the preimage of FQ(n) in ED under ψD. Then ψD induces injective maps

+)

+)

ψD(n) : ED(n)/E(n

D → FQ(n)/F(n

Q . into the one-dimensional Q-vector space FQ(n)/F(n

+)

+) D ∈

Q . Therefore rankED(n)/E(n

{0,1} for all n ∈ Nd. Let

+)

VDd := {n ∈ Nd | rankED(n)/E(n

D = 1} be the vanishing filtration jumps. We have #VDd = rankED.

In the next two subsections § 8.2.11 and § 8.2.29, we provide an upper bound on the local evaluation heights hv(ψD(n)) at all v ∈ MQ. From the definition of the local evaluation height, we need to consider an arbitrary (Qi)i∈V d

+)

m(ϵ) ∈ ED(n) ∖E(n

D and then provide an upper bound on log |cn|v −log ∥(Qi)i∈V d

m(ϵ)∥ED,v, where cn denotes the coefficient of xn−D in s := i∈V d

m(ϵ) fiQi. Here, | · |v denotes the usual v-adic norm on Q.

Definition 8.2.9. For a formal power series F(t1,...,td) ∈ k t1,...,td = n antn over a field k, the nth order jet of F is the degree-n homogeneous polynomial

Jn(F) ∈ k[t1,...,td](n) given by the sum of all the degree-n terms: Jn(F)(t1,...,td) :=

antn ∈ k[t](n).

|n|=n

Remark 8.2.10. In earlier work [Bos01, Bos04] on the algebraization of higher dimensional formal-analytic arithmetic varieties, it sufficed to filter the auxiliary

evaluation module using only the total vanishing order at the point 0. That we use the finer filtration with one-dimensional quotients has two advantages:

- (1) For the estimate of hv at an archimedean place v, using the product structure of Dd → X(C), we have an easy “variable by variable” subharmonic estimate similar to [CDT21, Lemma 2.4.1]. This obviates the blowingup method in [Bos01, §4.3.2], which gives an upper bound on the Mahler measure of the leading order jet polynomial Jn(F) ∈ Q[x](n), whereas the quantities that need to be estimated are the individual coefficients cn in that leading order jet. The discrepancy in these quantities is too sensitive

in the dimension d = dimXQ, which is fixed in [Bos01] whereas we want to have d → ∞ at the end.

- (2) The advantage for the hv estimate at a non-archimedean place v is crucial. Among all n with |n| = n, due to our specific construction of ED, we will


have a much better estimate of hv ψD(n) under the condition that {nj}dj=1 has asymptotically equidistributed components. Our complete filtration with including the lexicographical ordering allows us to take stock of this improvement. △

8.2.11. Archimedean estimate. Recall that by the same reduction argument as in the beginning of the proof of Lemma 7.4.1, we may assume that fi(φ(z)) is meromorphic on an open neighborhood of |z| ≤ 1, for all 1 ≤ i ≤ m.

For ease of notation, we use | · | to denote the usual absolute value | · |∞. The broader outline of the proof is similar to [Bos01, §4.3.3], with caveat the modification we described in Remark 8.2.10(1). Given s ∈ ψD(n)(EDn ∖ En

+

D ), we will follow [CDT21, § 2.4] in studying the nth (leading) order jet Jn (φ∗s)(z) ∈ C[z](n)

- at the point z = 0 ∈ Dd. Here and in the following, we use the notation n := |n|, and by a slight abuse of notation, we continue to denote φ : Dd → X(C) for the


analytic morphism x  → (φ(z1),...,φ(zd)) given by φ : D → C diagonally on each factor. By extension of that notation, and in a manner unifying § 6 and § 7.4, we consider for every r ∈ (0,1]d the analytic morphism

φr : Dd → Cd → X(C), z  → (φ(r1z1),...,φ(rdzd)).

We will use the Poisson–Jensen formula to bound log |cn| in terms of the jet function, then relate the resulting bound to the Chern form of L by means of the Poincar´e– Lelong formula. We follow the notations in § 7.4, and we borrow from (7.1.7) the notation for the slopes αk. In addition, for each n ∈ Nd, we define r(n) := (r(n1),...,r(nd)), where

r(t) :=

rk, if t/D ∈ [αk,αk+1), 1, if t/D &gt; m.

(8.2.12)

Throughout this section, z = (z1,...,zd) denotes the coordinate on Dd. We use the trivialization L⊗D|Cd

−→≃ OCd of L⊗D over AdC given by x−D  → 1. Under this identification, s/x−D = s · xD =: G(x) is naturally in Γ( X0,O X

) with vanishing order n. Since our analytic φr(n)-pullback is defined by xj = φr(n

0

j)(zj) = (φ′(0) · r(nj))zj + O(zj2), we have by construction that φ∗r(n)G has z = 0 vanishing order n, with cnφ′(0)n dj=1 r(nj)zn for the lexicographically minimal term

in Jn(φ∗r(n)G) (as well as the overall ≺-minimal term in φ∗r(n)G). However, since we only assume in this theorem the meromorphy (as opposed to the holomorphy) of

the pullbacks: φ∗fi ∈ M(D), the analytic germ φ∗r(n)G ∈ C z only extends meromorphically, rather than holomorphically through D. But if we choose h ∈ O(D) a holomorphic function such that h(0) = 1 and all h · φ∗fi ∈ O(D) are holomorphic, then h(z1)···h(zd) · φ∗r(n) G(z) ∈ O Dd is holomorphic throughout Dd, and has the same leading order jet Jn φ∗r(n)G as φ∗r(n)G.

This puts us in a position to use [CDT21, Lemma 2.4.1] for upper-bounding the requisite coefficient |cn| in terms of the Mahler measure of the (homogeneous) polynomial Jn φ∗r(n)G = Jn h(z1)···h(zd) · φ∗r(n)G , in which certainly the overall lexicographically lowest term is the monomial cnzn in the multidegree n:

d

log |cn| ≤ −nlog |φ′(0)|−

log Jn h(z1)···h(zd) · φ∗r(n)G µHaar.

nj log r(nj)+

Td

j=1

(8.2.13) We can connect this to Bost’s blowing up argument in [Bos01, Equation (4.28) in Lemma 4.13] which shows

log Jn h(z1)···h(zd) · φ∗r(n)G µHaar ≤

Td

log h(z1)···h(zd) · φ∗r(n)G µHaar

Td

log φ∗r(n)G µHaar + Oh(1). (8.2.14)

=

Td

To recall Bost’s argument, write h(z1)···h(zd) · G(φ∗r(n)(z)) =: k∈Nd c′kzk, and define

Ut(z) :=

c′kt|k|−nzk, for t ∈ C with |t| ≤ 1. (8.2.15)

k∈Nd

Then, by the z  → tz substitution,

log h(z1)···h(zd) · φ∗r(n)G µHaar(z) − nlog |t|.

log |Ut(z)|µHaar(z) =

Td

|t|Td

(8.2.16) In particular, T

log |Ut(z)|µHaar(z), which by (8.2.15) is clearly a subharmonic function in the single complex variable t, only depends on that complex variable t through |t| by means of the right-hand side of the identity (8.2.16). Hence the value

d

log h(z1)···h(zd) · φ∗r(n)G µHaar but is also the t ∈ T integral of T

of that function at t = 1, which equals T

d

log |Ut(z)|µHaar(z), is no less than its value at t = 0, which is the left-hand side of the requisite bound (8.2.14).

d

Next we follow the proof idea of [Bos20, Theorem 10.5.3], along with the discussion in [BC22, §§4.2–4.3] in order to pass from smooth Green functions to Cb∆ ones. By the product structure of L and the computation from the proof of Lemma 7.4.1,

we have

log ∥φ∗r(n)x−D∥(φ∗r(n)L) µHaar =

Td

d

j)(x−j D)∥O(D) µHaar

log ∥φ∗r(n

j=1 T

d

log+ |z|−1 c1 φ∗r(n

j)O(D) + ∥φ∗r(n

j)(x−D)∥φ∗

−

r(nj)O(D) |z=0 .

=

D

j=1

(8.2.17) Since x−D |x=0 is a Z-generator of the free Z-module O(D)0, we have

j)(x−D)∥O(D) |z=0= − deg O(D)0 = −D deg O(1)0. Putting together (8.2.13), (8.2.14), and (8.2.17), we have

∥φ∗r(n

log ∥φ∗r(n)s∥(φ∗r(n)L) µHaar

log |cn| −

Td

d

≤ −nlog |φ′(0)| −

nj log r(nj)

j=1

log |φ∗r(n)G(z)| − log ∥φ∗r(n)s∥φ∗r(n)L µHaar + Oh(1)

+

Td

d

log ∥φ∗r(n)x−D∥(φ∗r(n)L) µHaar + Oh(1)

= −nlog |φ′(0)| −

nj log r(nj) −

Td

j=1

d

= −nlog |φ′(0)| −

nj log r(nj)

j=1

  + Oh(1)

 

d

log+ |z|−1c1(φ∗r(n

deg (O(1)0) +

j)O(1))

+ D

D

j=1

d

d

= −nlog |φ′(0)| −

T(r(nj),φ) + Oh(1),

nj log r(nj) + D

j=1

j=1

(8.2.18)

where T(r(nj),φ)) is the Bost–Charles characteristic we defined in 7.1.2, and the final equality derives from the projection formula [BC22, Proposition 7.2.2] applied

j)) in Remark 7.3.2 and Lemma 7.4.5. We spell out that last step in more detail. Following the definitions of pullback of Hermitian vector bundles in[BC22, §7.1.1.1] and the arithmetic intersection number in [BC22, Equation 6.2.4], we have

to the morphism (ι,φr(n

j))∗O(1) · ([0],log+ |z|−1) = deg O(1)0 +

(ι,φr(n

log+ |z|−1c1(φ∗(O(1))).

D

By the projection formula [BC22, Proposition 7.2.2] together with Lemma 7.4.5, we derive the requisite equality

j))∗O(1) · ([0],log+ |z|−1) = T(r(nj),φ)), and the final line on (8.2.18) follows.

(ι,φr(n

+) D a

m(ϵ) ∈ ED(n) ∖ E(n

We claim that (8.2.18) implies for an arbitrary (Qi)i∈V d

uniform upper bound:

d

d

m(ϵ)∥ ≤ −nlog |φ′(0)|−

log |cn|−∥(Qi)i∈V d

nj log r(nj)+D

T(r(nj),φ))+o(D). (8.2.19)

j=1

j=1

As µHaar is not a continuous measure on Dd, we begin by approximating log+ |z|−1

by a sequence (gk)k∈N of smooth rotationally symmetric Green functions on D for the divisor [0]. Precisely, by [Bos20, page 268], we choose gk ∈ C∞(D) with supp(gk) ⊂ D, such that gk(z) = gk(|z|) and gk − log+ |z|−1 → 0 uniformly on D. Following the same argument as in the proof of Lemma 7.4.1 (see, for instance, [Bos20, pages. 270–271] for the one-dimensional case), we write πi ∂∂gk = −δ0 +µk, where µk is a smooth probability measure on D, and then, denoting by µdk the product measure induced from µk on Dd:

d

log ∥φ∗r(n)x−D∥φ∗(r(n)L) µdk = −D

gkc1(φ∗r(n

j)O(1)) + deg O(1)0

Dd

j=1 D

= −D

d

j))∗O(1) · ([0],gk).

(ι,φr(n

j=1

Moreover, since gk and µk are rotationally invariant, Poisson–Jensen gives:

log |cn| + nlog |φ′(0)| +

d

nj log r(nj) ≤

j=1

Dd

log |Jn(φ∗r(n)G)(z)| − log |z|n µdk

=

log |Jn(φ∗r(n)G)|µdk − n

Dd

log |z|µk;

D

and our previous argument gives

log |Jn(φ∗r(n)G)|µdk ≤

Dd

log |φ∗r(n)G|µdk.

Dd

Since µk is smooth on Dd and Dd is compact, there exists a constant Ck &gt; 0 depending only on d,gk,φ,r (but independent of n,D, and s), such that Ckφ∗r(n)ν = Ck dj=1 pr∗jφ∗r(n

j) ωFS ≥ µdk as a pointwise inequality for smooth (d,d)-forms on Dd.

Therefore, we have

log ∥(Qi)i∈V d

m(ϵ)∥ ≥ max

- 1

- 2


∥Qi∥2L ν

log ∥Qi∥ =

max

log

i∈Vmd (ϵ)

i∈Vmd (ϵ)

X(C)

- 1

- 2


- 1

- 2


∥φ∗r(n)Qi∥2(φ∗

r(n)L) µdk

≥ −

log

log Ck +

max

Dd

i∈Vmd (ϵ)

 

 

- 1

- 2


1 2

|fi(z)|d

md(D + 1)d max

≥ −

log Ck − log

+

log





1≤i≤m, z∈D

- 1

- 2


&gt; −Ck′ − dlog D +

∥φ∗r(n)s∥2(φ∗

r(n)L) µdk ≥ −Ck′ − dlog D +

log

Dd

log ∥φ∗r(n)s∥(φ∗r(n)L) µdk,

Dd

∥φ∗r(n)s∥2(φ∗

r(n)L) µdk

Dd

where Ck′ &gt; 0 is a constant only depending on d,m,{fi},gk,φ,r (but independent of n,D, and s), and the last inequality follows from the quadratic mean — geometric

mean inequality since µdk is a probability measure on Dd (see for instance [BGS94, (1.4.10)]).

We get:

m(ϵ)∥ ≤ − nlog |φ′(0)| −

log |cn| − log ∥(Qi)i∈V d

d

nj log r(nj) − n

j=1

log |z|µk

D

d

j))∗O(1) · ([0],gk) + o(D),

+ D

(ι,φr(n

j=1

(8.2.20) giving for any fixed γ ≥ 0 independent of k and D, and for all large enough k ≫ 1:

h∞(ψD(n)) + dj=1 nj log r(nj) D ≤

d

′

j))∗O(1) · ([0],gk)

limsup

(ι,φr(n

D→∞ |n|≥γD

j=1

− γ log |φ′(0)| +

log |z|µk ,

D

(8.2.21)

where the dash over the limit supremum indicates that we consider all n ∈ VDd with |n| ≥ γD and sharing some fixed r(n) (note that there are only (l + 1)d many possibilities of r(n)). Here, remarking that log |φ′(0)| &gt; 0 while the uniform limit gk → log+ |z|−1 on D implies

log |z|µk → 0,

D

the meaning of “large enough k” is specified by the positivity of the term log |φ′(0)|+ D log |z|µk. At this point, the requisite estimate (8.2.19) follows34 form the con-

vergence lim

(ι,φr(n))∗O(1) · ([0],gk) = O(1) · (ι,φr(n))∗([0],log+ |z|−1)

k→∞

d

=

T(r(nj),φ).

j=1

Armed with (8.2.19), and using inputs from the functional bad approximability theorems in § 3.2 (which are in place since, in all cases, the fi are holonomic functions; noting that the proof of Lemma 7.3.17 entails automatic holonomicity

from the condition log |φ′(0)| &gt; rh=1 max1≤i≤m bi,h), we now estimate the total contribution

+) · h∞(ψD(n)) =

rank E(n)/E(n

n∈Nd

h∞(ψD(n))

n∈VDd

of the archimedean height showing in the right-hand side of Bost’s slopes inequality

- (7.2.14). For any ϵ′ &gt; 0, Lemma 3.2.14 shows that all D ≫ϵ′,{fi} 1 satisfy


VDd ⊂ [0,(m + ϵ′)D]d .

(In the Lemma, we may pick ε := ϵ′/2 and we consider D ≫ϵ′,{fi} 1 such that ϵ′D/2 &gt; C(ε).) By (8.2.19), which by definition is an upper bound on the nth

archimedean evaluation height h∞(ψDn ), we have:

h∞(ψD(n))

n∈VDd

 

  + D

d

nj D

≤ −log |φ′(0)|

log r(nj) + T(r(nj),φ)) + o(Dd+1). (8.2.22)

|n|

−

j=1

n∈VDd

n∈VDd

34To be fully rigorous, the proof of (8.2.19) is completed by the paragraph below. We firstly note a mild sloppiness in our formulation due to the involvement of γ and the requirement to only work with the n constrained by |n|/D ≥ γ. In practical terms, we use a large deviations bound to show that |n|/D = d(m/2 + o(1)) for most n ∈ VDd , and take γ = d(m/2 − ϵ0) with ϵ0 → 0 in the end. Then (8.2.21) is used for these n, while a trivial estimate applies to the leftover meagre set of n.

In any case, here is a rigorous completion of the proof of the requisite bound (8.2.19). For any ϵ &gt; 0, we can pick k ≫ 1 (depending on d) such that D log |z| µk &lt; ϵ, and (ι, φr(n))∗ O(1) · ([0], gk) − dj=1 T(r(nj), φ)) &lt; ϵ. For this specific k, we consider D ≫ 1

such that the o(D) in (8.2.20) is &lt; ϵD/2. From (8.2.21),

h∞(ψD(n)) ≤ −n log |φ′(0)| −

d

nj log r(nj) + D

j=1

d

T(r(nj), φ)) + ϵ(n + D).

j=1

At this point (8.2.19) follows by Lemma 7.3.17 and Shidlovsky’s lemma, which give n = |n| = O(dD) for n ∈ VDd .

### We estimate the quantities

d

d

|n|,

(nj/D)log r(nj),

T(r(nj),φ))

j=1

j=1

n∈VDd

n∈VDd

n∈VDd

using the following consequence of Theorem 4.2.1, to the effect that most n ∈ VDd have uniformly distributed components. Similarly to § 6.2, recall from the statement

of Theorem 8.0.1, we use Pεd(N) ⊂ [0,N]d ∩ Zd to denote the subset of those n for which the normalized ([0,1),µLebesgue) discrepancy of {ni/N}di=1 is ≤ ε, and Bdε(N) to denote the complement of Pεd(N) in [0,N]d ∩ Zd.

Lemma 8.2.23. There is a function c : (0,1) → (0,1), such that the following holds.

Consider an ϵ′′ ∈ (0,1). Then, for all ϵ′ &gt; 0 small enough with respect to ϵ′′,

′′

d ((m + ϵ′)D) #VDd

# VDd ∩ Bϵ

′′)d ,

= O e−c(ϵ

lim

D→∞

where the implicit coefficient is absolute. Proof. Note that # VDd ∩ Bϵ

′′

′′

d ((m + ϵ′)D) ≤ #Bϵ

d ((m + ϵ′)D), and recall that

#VDd mdDd

rankED mdDd

lim

lim

=

= 1.

D→∞

d→∞

ϵ′′

d ((m+ϵ′)D) mdDd = O(e−cd) for some c =

Hence, it suffices to show that limD→∞ #B

c(ϵ′′) &gt; 0 and a small enough ϵ′. By Theorem 4.2.1, we have

′′

0(ϵ′′)d)),

d ((m + ϵ′)D)/((m + ϵ′)D)d = O(e−c

#Bϵ

lim

D→∞

with a certain c0(ϵ′′) &gt; 0 and an absolute implicit coefficient. For ϵ′ sufficiently small in terms of c0(ϵ′′), we will have limD→∞((m+ϵ′)D)d/(mD)d = O(ec

0(ε′′)d/2). We obtain the desired bound with c := c0/2. □

Now, for an arbitrary ϵ′′ &gt; 0, we pick the sufficiently small ϵ′ &gt; 0 as guaranteed

by Lemma 8.2.23, and apply Lemma 3.2.14 as discussed above to obtain that VDd ⊂ [0,(m + ϵ′)D]d for D ≫ 1. We obtain:

n∈VDd ∩Pdϵ′′((m+ϵ′)D) |n|

n∈VDd |n|

dmdDd+1 ≥ lim

lim

lim

lim

dD#VDd ≥ lim

D→∞

D→∞

d→∞

d→∞

√

′′

d ((m + ϵ′)D))(m + ϵ′)(1 − 2

(#VDd ∩ Pϵ

ϵ′′)/2 #VDd

lim

D→∞

d→∞

√

= (m + ϵ′)(1 − 2

ϵ′′)/2.

Here, the second inequality follows upon remarking that the definition of the discrepancy function implies |n| ≥ dD(m+ϵ′)(1−2

√

′′

d ((m + ϵ′)D); and the last equality follows from Lemma 8.2.23 which implies that, for fixed ϵ′′,ϵ′,

ϵ′′)/2 for all n ∈ Pϵ

′′

d ((m + ϵ′)D) #VDd

#VDd ∩ Pϵ

′′)d) = 1.

1 − O(e−c(ϵ

lim

lim

= lim

D→∞

d→∞

d→∞

Now we let ϵ′′ → 0 (this will force ϵ′ → 0). We get:

n∈VDd |n|

m 2

dmdDd+1 ≥

lim

lim

. (8.2.24)

D→∞

d→∞

Similarly, still directly from the definition of the discrepancy function, we have the following evaluation for all n ∈ VDd ∩ Pϵ

′′

### d ((m + ϵ′)D): d

−(nj/D)log r(nj) + T (r(nj),φ))

j=1

l

√

- 1

- 2


d m

(αk2+1 − αk2)log rk + O d(ϵ′ +

ϵ′′) ,

(αk+1 − αk) T (rk,φ) −

=

k=0

(8.2.25) recalling the notations (7.1.7) and (8.2.12). (The implicit coefficient here depends linearly on m|log r0| + T(1,φ).) A partial summation now gives

 

 

d j=1 −(nj/D)log r(nj) + T(r(nj),φ))

n∈VDd ∩Pdϵ′′((m+ϵ′)D)

lim

lim

dmdDd





D→∞

d→∞

l

√

( T(rk,φ) − T(rk−1,φ))2 log rk − log rk−1

- 1

- 2m


+ O((ϵ′ +

ϵ′′)),

= T(1,φ) −

k=1

(8.2.26) and the last error term goes to 0 once we take ϵ′′ → 0 (which implies ϵ′ → 0).

Further, for all n ∈ VDd , we certainly have the following trivial bound

d

−(nj/D)log r(nj) + T (r(nj),φ)) ≤ d(m + ϵ′)|log r0| + d T(1,φ),

j=1

and thus

d j=1 −(nj/D)log r(nj) + T(r(nj),φ))

n∈VDd ∩Bdϵ′′((m+ϵ′)D)

= 0. (8.2.27)

lim

lim

dmdDd

D→∞

d→∞

Combining (8.2.22), (8.2.24), (8.2.26), and (8.2.27), we arrive at our total archimedean evaluation height bound:

 

 

n∈VDd h∞(ψD(n))

lim

lim

dmdDd+1





D→∞

d→∞

(8.2.28)

l

( T(rk,φ) − T(rk−1,φ))2 log rk − log rk−1

m 2

- 1

- 2m


log |φ′(0)| + T(1,φ) −

≤ −

.

k=1

- 8.2.29. Non-archimedean estimate. The main idea here is similar to § 6.6. Let hfin(ψD(n)) denote v∤∞ hv(ψD(n)). For n ∈ VDd and a prime p, by definition,


hp(ψD(n)) is log p times the maximal p-adic valuation vp,n of the denominators of the (n − D)-th coefficient of i∈V d

m(ϵ) ∈ ED. Since all Qi(x) are Z-linear combinations of monomials xk with k ∈ [−D,0]d, it follows that vp,n is at most the maximum of the p-adic valuations of the denominators of the

m(ϵ) fiQi across all (Qi)i∈V d

xm coefficients of all fi(x) for all m with (nj − D)+ ≤ mj ≤ nj for all 1 ≤ j ≤ d; here for once we write (nj − D)+ := max(nj − D,0). We consider separately the

r h=1[1,...,bi,hn] and the ne

pieces of the p-denominators of the coefficients of fi(x):

i

 

 

d

vp,♭ n := max

j,1 · mj]···[1,...,bi

j,r · mj])

valp([1,...,bi

,





m⪯n, i∈Vmd (ϵ)

j=1

 

 

d

vp,♯ n := max

valp(max{mj,1})

ei

,

j





i∈Vmd (ϵ) (nj−D)+≤mj≤nj,∀1≤j≤d

j=1

where valp denotes the usual p-adic valuation with valp(p) = 1. Here we use the convention that for mj = 0, we set [1,...,bi

j,h · mj] = 1. By definition, we have

vp,n ≤ vp,♭ n + vp,♯ n. (8.2.30) We continue with the notations from § 8.2.11; in particular, VDd ⊂ [0,(m+ϵ′)D]d

′′

d ((m + ϵ′)D), we stick to the trivial bound. Observe that rh=1[1,...,(max1≤i≤m bi,h) · n] is a multiple of the denominators of the xn-coefficients of all f1,...,fm. By the prime number theorem, it follows that

by Lemma 3.2.14. We firstly discuss vp,♭ n. For the case n ∈ VDd ∩ Bϵ

r

vp,♭ n log p ≤

bi,h |n| + o(|n|). (8.2.31)

max

1≤i≤m

p

h=1

′′

d ((m + ϵ′)D), so that in particular |n| ≤ d(m+ϵ′)D, we have, as d → ∞:

Summing over all n ∈ VDd ∩Bϵ

n∈VDd ∩Bdϵ′′((m+ϵ′)D) p vp,♭ n log p

limsup

dmdDd+1

D→∞

′′

( rh=1 max1≤i≤m bi,h)(m + ϵ′)Dd dD

d ((m + ϵ′)D) mdDd

#VDd ∩ Bϵ

≤ limsup

D→∞

r

′′)d = od→∞(1).

bi,h (m + ϵ′)e−c(ε

= O

max

1≤i≤m

h=1

(8.2.32) For the case n ∈ VDd ∩ Pϵ

′′

d ((m + ϵ′)D): at a fixed p, our assumption on the denominator types of the fi says that the p-adic valuation of the denominators of the coefficients of all the monomials with exponent vectors ⪯ n in fi is at most

d

j,1 · nj]···[1,...,bi

j,r · nj] ;

valp [1,...,bi

j=1

for p &gt; (maxi,h bi,h)(m + ϵ′)D, this equals #{(j,h) : p ≤ bi

j,hnj}. Therefore, by the prime number theorem and the definition of τ♭♭(b), we have

lim

lim

D→∞

d→∞

n∈VDd ∩Pdϵ′′((m+ϵ′)D) p vp,♭ n log p

dmdDd+1 ≤

1 2

(m + ϵ′)τ♭♭(b) + oϵ′′→0(1). (8.2.33)

Combining (8.2.32) and (8.2.33), we get (noting that ϵ′′ → 0 has, by implication, ϵ′ → 0):

n∈VDd p vp,♭ n log p

- 1

- 2


mτ♭♭(b). (8.2.34)

dmdDd+1 ≤

lim

lim

D→∞

d→∞

Finally, we turn to vp,♯ n. For any n ∈ VDd ⊂ [0,(m + ϵ′)D]d, at a given p, we defined vp,♯ n as the maximal valuation of the denominators of the coefficients of all monomials dj=1 xmj j/mejij ranging over all i ∈ Vmd(ϵ) and all exponent vectors m such that (nj − D)+ ≤ mj ≤ nj for all 1 ≤ j ≤ d. It satisfies

 

 

d

vp,♯ n ≤ max

valp([max{nj − D,1},...,nj])

ei

j





i∈Vmd (ϵ)

j=1

(8.2.35)

d

≤ max

valp ([max{nj − D,1},...,nj]).

ei

1≤i≤m

j=1

It is here that we use the cutoff parameter ξ of the defining formula (6.0.5). Summing over all p ≥ ξD, we derive the estimate

d

vp,♯ n log p ≤ max

valp([max{nj − D,1},...,nj])log p.

ei

1≤i≤m

j=1 p≥ξD

p≥ξD

(8.2.36) Since the n ∈ Pϵ

′′

### d ((m + ϵ′)D) have uniformly distributed components up to normalized discrepancy ≤ ϵ′′, Lemma 5.0.4 with the prime number theorem yields

 

 

vp,♯ n log p





n∈VDd ∩Pdϵ′′((m+ϵ′)D)

p≥ξD

(8.2.37)

√

′

ei (m + ϵ′)d−1Dd+1Im+ϵ

ϵ′′) + o(Dd+1) .

≤ d max

ξ (ξ) 1 + O(

1≤i≤m

The complementary meagre set of n is once again handled by the trivial estimate:

p≥ξD vp,♯ n log p dmdDd+1

′′)d

ei (m + ϵ′)e−c(ϵ

= O max

1≤i≤m

n∈VDd ∩Bdϵ′′((m+ϵ′)D)

= od→∞(1).

(8.2.38) Therefore, taking d → ∞ and noting again that ϵ′′ → 0 entails ϵ′ → 0, we arrive

at the limit majorization

lim

lim

D→∞

d→∞

n∈VDd p≥ξD vp,♯ n log p

(max1≤i≤m ei)Iξm(ξ) m

dmdDd+1 ≤

. (8.2.39)

It remains to estimate the p ≤ ξD contribution. Here we use the fact that the

multi-index i ∈ Vmd(ϵ) is ϵ-balanced. Therefore, once again by the prime number theorem (indicating that we only count valp = 1), we have asymptotically as D →

### ∞:

 

 

d

vp,♯ n log p ≤

max

ei

valp([1,...,nj])

log p

j





i∈Vmd (ϵ)

j=1

p≤ξD

p≤ξD

 

 

d

≤

max

ei

log p + o(D)

j





i∈Vmd (ϵ)

j=1

p≤ξD

m i=1 ei

= dξD

+ O(ϵ) + o(D).

m

Therefore, once we let D → ∞ followed by d → ∞ and then ϵ′′ → 0 (entailing ϵ′ → 0), we derive

ξ( mi=1 ei) + O(ϵ) + (max1≤i≤m ei)Iξm(ξ) m

n∈VDd vp,♯ n log p

dmdDd+1 ≤

. (8.2.40)

lim

lim

D→∞

d→∞

Conclusion of the proof of Theorem 8.0.1. We derive the desired bound from Bost’s slopes inequality (7.2.14), upon collecting Lemma 8.2.5 and the estimates (8.2.28),

- (8.2.34), and (8.2.40), and finally by letting ϵ → 0 in the end. The proof of (8.0.5) differs only in the archimedean evaluation height estimate,


upon replacing L by L′ = lh=0 L⊗rhsh and inputting the bound from § 7.6. □

- Remark 8.2.41. In the case (such as we have in all our applications in this paper)

that the m-dimensional Q(x)-vector space SpanQ(x){f1,...,fm} is closed under differentiation, we can apply the more elementary Shidlovsky lemma (Theorem 3.2.8, which is much easier to prove and effectivize than Theorem 3.2.13); in this situation, the statement of Lemma 3.2.14 applies even with ϵ = 0. In this situation, the large deviations bound quoted from Theorem 4.2.1 in the proof can be replaced by the most rudimentary weak law of large numbers. △

- Remark 8.2.42. The proof immediately gives the following formal generalization to a number field K. For each σ : K → C, we consider a holomorphic mapping


φσ : (D,0) → (C,0) with φ′σ(0) ̸= 0. Assume there exists an m-tuple f1,...,fm ∈ K x of K(x)-linearly independent formal functions with denominator types of the form

∞

xn nei[1,...,bi,1 · n]···[1,...,bi,r · n]

, ai,n ∈ OK,

fi(x) = ai,0 +

ai,n

n=1

where ei,bi,j are the same as in Theorem 6.0.2, and such that for all i ∈ {1,...,m} and σ : K → C,we have fi(φσ(z)) ∈ C z convergent on |z| &lt; 1. If

1 [K : Q] σ:K →C

log |φ′σ(0)| &gt; σm,

then all fi are holonomic functions, and m ≤ σ:K →C T2

log |φσ(z) − φσ(w)|µHaar(z)µHaar(w) ( σ:K →C log |φ′σ(0)|) − [K : Q](τ♭♭(b) + τ♯(e))

.

The convexity improvements also extend in the obvious way. △

- 8.3. The slopes method in Theorem 6.0.2. We showed in § 8.1 that Theorem 7.0.1 formally implies the corresponding particular case Corollary 6.0.14 of Theorem 6.0.2. In this brief section, we comment how Theorem 6.0.2 can be more directly recovered in the framework of the preceding proof.


In constructing the Euclidean lattice ED, in addition to only considering the

split-variable products fi with i ∈ Vmd(ϵ), we may also — as in the Thue–Siegel lemma construction in § 6.2 — constrict the monomials xk to have exponent vec-

tors k with uniformly distributed components {ki}. More precisely, define the free Z-module:

## fi Zxk,

ED :=

i∈Vmd (ϵ), k/D∈Pϵd

where Pϵd was defined in (6.2.1). Then indeed we have the requisite double limit lim

rkED mdDd

= 1.

lim

D→∞

d→∞

We equip ED with the Euclidean metric that makes {fixk}i∈V d

m(ϵ),k/D∈Pϵd an orthonormal basis.

In Theorem 6.0.2, we are given a set of l + 1 holomorphic mappings (6.0.7), and corresponding division point parameters 0 = γ0 &lt; γ1 &lt; ... &lt; γl &lt; γl+1 := m. Like in § 6.4, the meaning of these numbers is that we will use the Poisson–Jensen formula for φk(zj) for the unique k = k(j) determined by nj/D ∈ [γk,γk+1); we use φl(zj) for nj/D ∈ [m,m + ϵ′). We continue to use VDd to denote the set of n such that rankED(n)/E(n

+)

D = 1; recall that for D ≫ 1, we have VDd ⊂ [0,(m + ϵ′)D]d. For all n ∈ VDd , the ensuing evaluation height estimate is

 

 

d

h∞(ψD(n)) ≤ D

tj log |φk(j)(zj)|

max

µHaar





t∈Pϵd

Td

j=1

d

− |n|log |φ′l(0)| −

nj log |φ′k(j)(0)/φ′l(0)| + o(D).

j=1

As in any case we have the trivial bound

 

 

d

≤ dmax

log |φk|,

tj log |φk(j)(zj)|

max





k,T

t∈Pϵd

j=1

an argument similar to § 8.2.11 shows

 

 

 

 

n∈VDd ∩Pdϵ′′((m+ϵ′)D) h∞(ψD(n))

n∈VDd h∞(ψD(n))

≤ lim

lim

lim

lim

dmdDd+1

dmdDd+1









D→∞

D→∞

d→∞

d→∞

 

 

 

 

d

1 d Td

≤ lim

tj log |φk(j)(zj)|

max

µHaar





d→∞

t∈Pϵd, n∈Pdϵ′′((m+ϵ′)D)





j=1

l

√

(γk2+1 − γk2)log |φ′k(0)|

- 1

- 2


m 2

log |φ′l(0)| −

+ O(ϵ′ +

ϵ′′)

−

|φ′

l(0)|

k=0

′′

d ((m + ϵ′)D), asymptotically as d → ∞, almost all z ∈ Td have the property that for every k ∈ {0,1,...,l}, the set {zj}k(j)=k is equidistributed in the uniform measure µHaar of T. Mirroring § 6.4, we thus define a function Φφ,γ on T by the piecewise splicing rule35

Given n ∈ Pϵ

mt−γk

Φ(e2πit)φ,γ := φk e2πi

γk+1−γk , for t ∈ [γk/m,γk+1/m).

In (6.0.8), we have gφ,γ(t) = log |Φφ,γ(e2πit)|. Then, as in § 6.5.15, we have

 

 

 

 

d

1 d Td

tj log |φk(j)(zj)|

lim

lim

lim

max

µHaar





ϵ′,ϵ′′→0

ϵ→0

d→∞

t∈Pϵd, n∈Pdϵ′′((m+ϵ′)D)





j=1

1

t · gφ∗,γ(t)dt.

=

0

The argument for the non-archimedean estimate is the same as § 8.2.29, and we recover the thesis of Theorem 6.0.2:

′ k(0)|

1 0 2t · gφ∗,γ(t)dt + m1 lk=1 γk2 log |φ

|φ′k−1(0)| log |φ′

m ≤

. (8.3.1)

l(0)| − (τ♭♭(b) + τ♯(e))

Let us for concreteness now specialize to the setup φk(z) := φ(rkz) of § 7.4; the argument there can equally be adapted to the general situation. If now we select our division parameters γ to be the slopes γk := βk(s∗h) in Theorem 7.6.4 (assume the linear algebra condition of that theorem to be satisfied), then by § 8.1, we have

l

1

rk rk−1

1 m

2t · gφ∗,γ(t)dt +

γk2 log

0

k=1

l

1

1 m

2t(log |Φ|)∗(e2πit)dt −

(γk2+1 − γk2)log rk

=

0

k=0

l

1 m

≥ L′ · L′ −

(βk2+1 − βk2)log rk

k=0

l

1 m

= L′ · L′ +

βk2(log rk − log rk−1)

k=1

l

1 m

= L′ · L′ +

βk(Lrk · L′ − Lrk−1 · L′)

k=1

l

1 m

= L′ · L′ + L′ · L1 −

(βk+1 − βk)Lrk · L′

k=0

= L′ · L1,

which is the numerator of the bound that we obtained in § 8.2. In practice, § 8.1.16 suggests these two bounds to be pretty close. In particular, numerically speaking,

35Note that this function is different from the multivariable Φ in § 6.4.

we do not need γk or βk to be exact the heuristically optimal choice. The bound (8.3.1) holds for any choice of γ = {γk}.

9. The relationship between Y (2) and Y0(2)

There is a natural identification of Y (2) with P1 ∖{0,1,∞} given by the coordinate λ with equation (1.2.8). If we let Y0(2) denote the modular curve of level Γ0(2), then Y0(2) is also rational with a hauptmodul

∞

λ λ − 1

∆(2τ) ∆(τ)

, q = e2πiτ, (9.0.1)

(1 + qn)24 = −256 ·

= −256q

h := λ +

n=1

where this time we write q = e2πiτ in comparison to q = eπiτ in equation (1.2.8). Just as with λ, we also view h by abuse of notation as a function of the parameter q ∈ D. The parameter h gives an identification of Y0(2) with P1 ∖ {0,∞}. The map Y (2) → Y0(2) of modular curves is smooth as a map of algebraic stacks, but not of the underlying coarse moduli spaces. To properly account for this, it is better to remember that Y0(2) has an elliptic point of order 2 at h = 4, which is the branch point of the double covering λ  → h = λ2/(λ − 1), with λ = 2 for its unique preimage: the ramification divisor of the branched covering Y (2) → Y0(2) as algebraic curves. On the stacks level, Y (2) → Y0(2) is an ´etale map which is a Galois covering of degree 2, and so there is a natural relation between invariant functions on Y (2) and functions on Y0(2).

However, as we shall see below, this relationship also respects some arithmetic properties of the corresponding power series expansions. First we remark that the transformation

x

x − 1 ∈ Z x (9.0.2) is an involution of P1 ∖ {0,1,∞} that preserves 0 and swaps 1 and ∞. The integrality properties of this map (and its inverse) means that if f(x) ∈ Q x has a certain denominator type then so does f(w(x)). Second, we note that the map w of equation (9.0.2) is precisely the non-trivial Galois automorphism of (the function field of) Y (2) over Y0(2).

w : x  →

Lemma 9.0.3. Let S ⊂ P1 ∖ {0,1,∞} be a finite set invariant under the involution w of equation (9.0.2), and define T ⊂ P1 ∖ {0,∞} to be the image of S under the map x  → y, where

x2 x − 1

x x − 1

y := x + w(x) = x +

. (9.0.4) Consider c1,...,cr ∈ [0,∞), and let f(x) ∈ Q x be a power series of the form

=

∞

xn

r i=1[1,...,cin] ∈ Q x , an ∈ Z ∀n ∈ N, (9.0.5)

f(x) =

an

n=0

which converges on a neighborhood of x = 0 and continues analytically as a holomorphic function along all paths in P1 ∖ {0,1,S,∞}. Then:

- (1) The function f (w(x)) ∈ Q x is also of the form (9.0.5).
- (2) If f(x) = f(w(x)), then we may use (9.0.4) to formally write f(x) as a power series f(x) = F(y) ∈ Q y that satisfies


∞

yn

r i=1[1,...,2cin] ∈ Q y , bn ∈ Z ∀n ∈ N, (9.0.6)

2F(y) =

bn

n=0

converges in a neighborhood of y = 0, continues analytically as a holomorphic function along all paths in P1 ∖ {0,4,∞,T}, and has finite local monodromy36 of order dividing 2 around the point y = 4.

x x − 1

Conversely, if 2F(y) has the form (9.0.6), then 2F x +

has the form (9.0.5), and if F(y) has the analyticity properties on P1 ∖ {0,4,∞,T} spelled out in (2), then F x +

x x − 1

has the analytic continuation property on P1 ∖ {0,1,S,∞}.

Proof. The function-theoretic claims follow directly from Galois theory and the fact that x  → w(x) is the automorphism of Y (2) over Y0(2). Hence it suffices to establish the claims concerning integrality. Property (1) is clear from the integral coefficients in the expansion w(x)n = (−1)nxn(1 − x)−n ∈ xnZ x together with the remark that the denominator type ri=1[1,...,cin] is nested by division under n  → n + 1. Let x and y be related by the identity (9.0.4). Since both the elementary symmetric functions in x and w(x) = x/(x − 1) are equal to y = x + w(x) = xw(x), we may define polynomials Pn(y) by the rule

Pn(y) := xn + (x/(x − 1))n. (9.0.7) Then P0(y) = 2, P1(y) = y, and there is the elementary recurrence

Pn(y) = yPn−1(y) − yPn−2(y).

We find that Pn(y) has degree n and vanishes at y = 0 to order ⌈n/2⌉. Let us suppose now that we have a function f(x) = Anxn whose coefficients An are rational numbers with an := An ri=1[1,...,cin] ∈ Z. Then, in property (2) under proof, we exploit the assumption f(w(x)) = f(x) to write

x x − 1

= 2F(y) = AkPk(y) =: Bnyn.

f(x) + f

The middle equality defines a legitimate Q y series since Pk(y) is divisible by y⌈k/2⌉, and it can be taken as a definition. To be more precise, all the nonzero coefficients of the polynomial Pk(y) occur in the degree range [k/2,k], and they are integers. Thus Pk(y) contributes to the yn term only for k ∈ [n,2n], and

x2 x − 1

x x − 1

bn := Bn ri=1[1,2,...,2cin] ∈ Z. Conversely, since x +

=

, if we write

k

x2k (x − 1)k

x x − 1

Anxn = Bk x +

= Bk

,

then the terms on the right-hand side contributing to An occur only for k ≤ n/2. □ Motivated by this lemma, we have the following:

36In this generality, by a “finite local monodromy of order dividing 2” we simply mean that if γ : (0, 1] → P1 ∖ {0, 4, ∞, T} is any path with origin limt→0+ γ(t) = 0, and π is a simple loop around y = 4 in P1 ∖ {0, 4, ∞, T} based at the endpoint γ(1), then the analytic continuations of f(y) at the ends of the concatenated paths γ and π2 · γ are equal. This, of course, agrees with the usual notion in the special (finite-dimensional) case of a local system on P1 ∖ {0, 4, ∞, T}.

Definition 9.0.8. Let F(x) ∈ Q x . We define the plus and minus symmetrization functions F+(y) and F−(y) to be the elements of Q y such that

x x − 1

F+(y) = F(x) + F

,

(9.0.9)

x x − 1

x x − 1

F−(y) = x −

F(x) − F

,

x2 x − 1

x x − 1

. △

=

where y := x +

We connect these symmetrizations to the analytic resolvents φ∗f ∈ O(D) in the context of the arithmetic holonomy bounds. We firstly introduce an ad hoc definition (which will only be used in Lemma 9.0.13):

Definition 9.0.10. A holonomic descent datum is a tuple

Rf = UY (2),Σ0Y (2),Σ1Y (2),f consisting of:

- (1) A contractible open neighborhood 0 ∈ UY (2) ⊂ C ∖ {2} which is invariant under the involution w.
- (2) Finite subsets Σ0Y (2) ⊂ UY (2) and Σ1Y (2) ⊂ Y (2) = C∖{0,1}, both invariant under the involution w.
- (3) A holomorphic function f ∈ O UY (2) which is w-invariant (f(w(x)) = f(x)) and analytically continuable as a holomorphic function along all paths in P1 ∖ {0,1,Σ0Y (2),Σ1Y (2),∞}.


To every such datum Rf, we attach a quotient datum QF = UY

0(2),Σ0Y

0(2),Σ1Y

0(2),F as follows. By expressing the w-invariant power series expansion f(x) ∈ C x formally into y := x+w(x), we have attached as37 in Lemma 9.0.3 a unique formal power series F(y) = Ff(y) ∈ C y such that

x x − 1

= f(x). (9.0.11)

F(y) = F(x + w(x)) = F x +

0(2) to be the images of Σ0Y (2), Σ1Y (2), and UY (2), under the map

In a similar manner, we define Σ0Y

0(2), Σ1Y

0(2), and UY

x x − 1

x  → y := x + w(x) = x +

of (9.0.4). △ For brevity we also adopt the following definition, which formalizes the idea of

the univalent leaves from Proposition 2.9.3.

Definition 9.0.12. Consider two pointed Riemann surfaces (D,O) and (X,P) and an open neighborhood P ∈ U ⊂ X. A holomorphic mapping φ : (D,O) → (X,P)

37Except that, now in the analytic context, we can assume f ∈ C x rather than f ∈ Q x ; the proof, of course, is the same.

has a univalent leaf over U at O if φ maps the connected component of φ−1(U) containing O conformally isomorphically onto U:

φ : φ−1(U) O −→≃ U. We refer to φ−1(U) O ⊂ D itself as the univalent leaf (at O over U). △ Lemma 9.0.13. Let Rf be a holonomic descent datum with quotient QF. Let φY (2) be a holomorphic mapping that obeys

φY (2) : D → C ∖ {1,Σ1Y (2)}, φ−Y1(2)(0) = {0}, and which has a univalent leaf φ−Y1(2) UY (2)

over UY (2) at 0 ∈ D containing all the pre-images of Σ0Y (2) under φY (2).

0

Suppose that

w(φY (2)(z)) = φY (2)(−z). (9.0.14) The pullback φ∗Y (2)f is holomorphic on D. If φY

0(2) is the holomorphic map φY

√z ∈ O(D), (9.0.15) then:

0(2)(z) := φY (2) √z + φY (2) −

- (1) φ−Y1

0(2)(0) = {0}.

- (2) The range of φY

0(2) omits Σ1Y

0(2).

- (3) The ramification indices of φY

0(2) are even at all points of the fiber φ−Y1

0(2)(4).

- (4) The neighborhood UY

0(2) ∋ 0 is a contractible domain, and φY

0(2) has a univalent leaf over UY

0(2) at 0 ∈ D, which furthermore contains all the pre-images of ΣY

0(2) under φY

0(2).

- (5) F|UY0(2) ∈ O UY


0(2) is holomorphic, and the following relation holds: F φY

0(2)(z) = f φY (2)(√z) = f w φY (2)(√z)

f φY (2)(√z) + f φY (2)(−

√z) 2 ∈ O(D).

(9.0.16)

=

0(2) is holomorphic on D. Conversely, every holomorphic mapping φY

In particular, the pullback of F by φY

0(2) ∈ O(D) obeying the conditions (1) through (4) determines through (9.0.15) a unique pair φY (2),w ◦ φY (2) of holomorphic mappings

φ : D → C ∖ {1,Σ1Y (2)}, φ−1(0) = {0} subject to w (φ(z)) = φ(−z). Proof. The holomorphy of φ∗Y (2)f on D follows directly from Proposition 2.9.3 with Ω := φ−Y1(2)(UY (2))

, as f ∈ O UY (2) . We observe that UY

0(2) — a domain,

0

by the open mapping theorem — is also a topological disc, as UY (2) ⊂ C ∖ {2} while the map y := x2/(x − 1) has x ∈ {0,2} for its only ramification points, with branching values y ∈ {0,4}.

Assume now the symmetries f(x) = f(w(x)) and w(φY (2)(z)) = φY (2)(−z), and define the manifestly holomorphic map φY

0(2) ∈ O(D) by (9.0.15). It is the

w(φY (2)(z)) = φY (2)(−z) symmetry that allows to descend the analytic data to the Y0(2) picture, as the plus-symmetrization of φY (2):

0(2)(z) := φY (2) √z + φY (2) −

√z ∈ O(D)

φY

= φY (2) √z + w φY (2) √z

(9.0.17)

φY (2)(√z)2 φY (2)(√z) − 1

.

=

The second line — together with the definitional fact that Σ1Y (2) is the full inverse image of Σ1Y

0(2) under the double covering map y = x+w(x) — shows that the range of φY

0(2) omits the set Σ1Y

0(2), as φY (2) omits the corresponding set Σ1Y (2). The third line shows that φY

0(2) satisfies φ−1(0) = {0} and has even ramification indices at all points in the fiber φ−Y1

0(2)(4) = φ−Y1(2)(2). Applying F(x + w(x)) = f(x) = f(w(x)) for the x = φY (2)(√z) given on the second line in (9.0.17), we get (9.0.16), and in particular the holomorphy of φ∗Y

0(2)F ∈ O(D). Lastly, the holomorphy F|UY0(2) ∈ 0(2) follows directly from the corresponding holomorphy f|UY(2) ∈ O UY (2)

- O UY


thanks to the defining equation F(x + w(x)) = f(x) and the definition of UY

0(2) as the x + w(x) image of UY (2).

For the converse, we get by the formal binomial expansion — choosing any branch for the square root signs — a power series φY (2) ∈ C z from resolving the quadratic relation on the third line in (9.0.17) with z changed to z2:

0(2)(z2) + φY

0(2)(z2) · φY

0(2)(z2) − 4 2

φY

. (9.0.18)

φY (2)(z) :=

The conditions on φ−Y1

0(2)(0) = {0} and on even ramification indices for φY

(2) along φ−Y1

0

0(2)(4) show that the formal function (9.0.18) is in fact holomorphic on a

neighborhood of D, and satisfies φ−Y1(2)(0) = {0} and w φY (2)(z) = φY (2)(−z). The other choice of the square roots sign in (9.0.18) leads to the argument sign

swap φY (2)(−z), and the pair φY (2),w ◦ φY (2) is uniquely determined from φY

0(2)

and satisfies (9.0.17), whence the range property φY (2) : D → C ∖ {1,Σ1Y (2)} is also inherited. □

We spell out as a separate corollary the case that we will use of analytic pullbacks of the hauptmodul map (9.0.1). This should be regarded as a stacky version for Y0(2) of Proposition 2.9.3 on overconvergence. Corollary 9.0.19. Consider an arbitrary power series F ∈ C y that defines a holomorphic function on a contractible open neighborhood 0 ∈ UY

0(2) ⊂ C ∖ {4}. Suppose Σ0Y

0(2) and Σ1Y

0(2) ⊂ C are finite subsets such that F(y) continues analytically as a holomorphic function along all paths in y ∈ P1 ∖ {0,4,Σ0Y

0(2) ⊂ UY

0(2),Σ1Y

} and has around y = 4 a finite local monodromy of order dividing 2. Let h : D → C be the map (9.0.1).

0(2)

0(2) : D → C ∖ Σ1Y

Then, under any holomorphic mapping φY

0(2) that has a univalent leaf over UY

0(2) at 0 ∈ D containing φ−1 Σ0Y

0(2) , and which factors as a composition φY

0(2) = h ◦ ψY

0(2) : D → D with ψY−1

0(2) for some holomorphic ψY

0(2)(0) = {0}, the pullback of F is holomorphic: φ∗Y

0(2)F ∈ O(D).

Proof. Define UY (2) := y−1 UY

0(2) as the full inverse image under the map y := x + w(x) = x2/(x − 1). Since 4 ∈/ UY

0(2), this neighborhood UY (2) ∋ 0 is also contractible. Setting also f(x) := F(y) = F(x + w(x)) and Σ0Y (2) := y−1 Σ0Y (2) , Σ1Y (2) := y−1 Σ1Y (2) , we have thus constructed a holonomic descent datum Rf with quotient QF = UY

0(2),Σ0Y

0(2),Σ1Y

0(2),F . Since (with our assumptions on ψY

0(2) = h◦ψψ

0(2)) the maps of the form φY

Y0(2)

satisfy the conditions (1) through (4) in Lemma 9.0.13, the converse direction of the lemma then constructs a holomorphic mapping φY (2) : D → C ∖ {1,Σ1Y (2)} with φ−Y1(2)(0) = {0} and w φY (2)(z) = φY (2)(−z), and inducing a conformal isomorphism φ−Y1(2) UY (2) 0 −→≃ UY (2): a univalent leaf over UY (2) at 0 ∈ D. The forward direction of Lemma 9.0.13 now proves the holomorphy φ∗Y (2)f ∈ O(D) together with the symmetrization relation (9.0.16), which in particular manifests the holomorphy φ∗Y

0(2)F ∈ O(D). □

Basic Remark 9.0.20. We combine and interpret Lemmas 9.0.3 and 9.0.13 as follows. For the remainder of our paper, we will consistently reserve the letter y to denote the covering y := x2/(x − 1). Suppose given a Q(x)-vector space H generated by Q x power series of the arithmetic type (9.0.5), holomorphic on some neighborhood UY (2) ∋ 0, and analytically continuing as holomorphic functions along all paths in P1 ∖ {0,1,S,∞}. Lemma 9.0.3 then constructs a corresponding Q(y)vector space Hw=1 over Q(y) of functions on P1 ∖ {0,4,T,∞}, with at most Z/2 local monodromy around y = 4, and satisfying the arithmetic condition (9.0.6). Moreover, from basic Galois theory, we have

dimQ(x) H = dimQ(y) Hw=1. (9.0.21) Explicitly, we have dimQ(y)(Q(x)) = 2 with a basis given by 1 and y− = x−

x x − 1

. There is an isomorphism of Q(y)-vector spaces H = Hw=1 ⊕ Hw=−1 given by

x x − 1

x x − 1

F(x)  → F+(y),F−(y)/y− = F(x) + F

,F(x) − F

,

and an isomorphism Hw=1 → Hw=−1 given by multiplication by y−. Hence

1 2

dimQ(y) Hw=1 =

dimQ(y) H = dimQ(x) H. One can now ask what happens (for example) to a holonomy bound of the form:

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |φ′(0)| − σ

dimQ(x) H ≤ T2

, (9.0.22)

when translated from the Y (2) or Q(x) domain into the Y0(2) or Q(y) domain?

The answer to this question is that the corresponding bounds (9.0.22) are, like the dimensions (9.0.21) themselves, also equivalent in the framework of Theorem 2.5.1. Firstly, we need to make precise what we mean by the Y (2) versus the Y0(2) domain in the context of formal-analytic arithmetic surfaces and arithmetic holonomy bounds. This is the content and purpose of Lemma 9.0.13. Coming from the setting of § 2.9.5, “using the Y (2) domain” refers to the holomorphic mappings

φ = φY (2) : D → C∖{1} = Y (2)∪{0} with φ−1(0) = {0}, and therefore factorizing

- as φY (2) = λ ◦ ψY (2),

where ψY (2) : D → D is a holomorphic map still having ψY−(2)1 (0) = {0}. The proof of this factorization (cf. [Car54, §§ 4.11, 4.12] for the details) reduces to the fact that τ  → λ(τ), τ : H → P1 ∖ {0,1,∞} is a universal covering map

- at τ(i) = 1/2. On the other hand, the basic properties of the modular lambda map also include λ(τ + 1) = λ(τ)/(λ(τ) − 1) in the τ ∈ H domain, that is λ(−q) = w(λ(q)) in the q = eπiτ ∈ D domain. Therefore, if we impose the condition ψY (2)(−z) = −ψY (2)(z) on the map ψY (2), then the involution w acts


as w(φY (2)(z)) = φY (2)(−z). In the special case that ψY (2) : (D,0) −→≃ (Ψ,0) is the Riemann map of a contractible domain Ψ with 0 ∈ Ψ ⊂ Ψ ⊂ D, this condition simply amounts to asking for the domain Ψ to be symmetric across the origin. We further assume that the open neighborhood UY (2) of the origin meets the conditions of Lemma 9.0.13: namely, w UY (2) = UY (2), and φ−Y1(2) UY (2) 0 −→≃ UY (2) is a univalent leaf of φY (2) at 0 ∈ D containing all pre-images of Σ0Y (2). We note that this property implies, but is stronger than, the corresponding property for the inner map ψY (2) in the factorization φY (2) = λ ◦ ψY (2).

We are now in the realm of Lemma 9.0.13, where we may look for a decomposi-

tion S = Σ0Y (2) ⊔Σ1Y (2) with Σ0Y (2) ⊂ UY (2) and φY (2) : D → C∖{1,Σ1Y (2)}. Under these conditions, we obtain from φY (2) a map φY

0(2) such that φ∗Y (2)f and φ∗Y

0(2)F are meromorphic on D for any f ∈ H or F ∈ Hw=1 respectively.

0(2) for the analytic mapping φ, and with correspondingly the terms σ := τ(b), resp. σ := τ(2b) = 2τ(b) under the formulation of Theorem 2.5.1, that we are comparing the holonomy quotients (9.0.22) under the dictionary supplied by Lemma 9.0.3.

It is with these choices φY (2) and φY

We now substantiate our claim that these two quotients (9.0.22) are exactly equal. The preceding analysis relies on the fact that the map Y (2) → Y0(2) of algebraic stacks is ´etale. On the other hand, as the branched double covering of rational algebraic curves X(2) → X0(2) is totally ramified over the center h = 0 (the cusp τ = i∞) of our formal function expansions, it follows by the projection formula in Lemma 7.4.5 that both the corresponding integral and conformal radius terms on the Y0(2) version of the holonomy quotient (9.0.22) are exactly scaled by the degree of that covering (which in our case is equal to two). In our basic situation, we can see this in a very direct and explicit way as follows. Let us write H(τ) for the hauptmodul h evaluated at e2πiτ, and L(τ) for λ evaluated at eπiτ, both with τ in the upper half plane H. If ψY (2)(eiθ) = e2πiτ with τ ∈ H, then, making some (consistent) choice of square roots, we have

0(2)(eiθ) = h(e2πiτ) = H(τ), whereas

φY

L(τ) L(τ) − 1

φY (2)(eiθ/2) = λ(eπiτ) = L(τ), φY (2)(−eiθ/2) = L(τ + 1) =

.

In particular, the Y (2) integral involving log |L(τ) − L(σ)| becomes, after dividing the integral up into four pieces, an integral of

log |L(τ) − L(σ)| + log

L(σ) L(σ) − 1

+log L(τ) −

+ log

L(τ) L(τ) − 1 − L(σ)

L(τ) L(τ) − 1 −

L(σ) L(σ) − 1

.

But now (using only the multiplicativity property of the logarithm and some elementary algebra) this is exactly

L(τ) L(τ) − 1 − L(σ) −

L(σ) L(σ) − 1

2log L(τ) +

= 2log |H(τ) − H(σ)|.

Taking into account the factors of 2 coming from the various scalings, this means that the integral in the Y0(2) domain is precisely double the integral in the Y (2) domain. On the other hand, the conformal radius is also squared (this is clear for the factors of ψY (2) and ψY ′(2) together with the equality |h′(0)| = 256 = |λ′(0)|2), and so the logarithm of the conformal radius is also doubled. At the same time, in the context of Lemma 9.0.3, the invariant σ = ri=1 ci is also doubled, and so is the invariant τ(b) in the context of Theorem 2.5.1.

In summary, the bound (9.0.22) applied to dimQ(x) H and dimQ(y) Hw=1 (which are equal by equation (9.0.21)) gives the same result in both cases. This therefore gives a (rough) equivalence between these two problems on both the arithmetic and the analytic sides. However, it is also important to note is that this crisp equivalence of the bounds only applies to the framework of the crude denominator types as stated in Theorem 2.5.1 or Lemma 9.0.3, and that there is still a difference once we start to consider refined denominators data, such as with the τ♯ from the added integrals in § 6. We shall see in § 10.3 that it can then be advantageous to perform the φY (2) ⇝ φY

0(2) analytic descent passage that we detailed in this Basic Remark. △

10. Pure functions on P1 ∖ {0,1,∞} and on P1 ∖ {0,4,∞}

The goal of this section is to write down a number of G-functions with nice integrality properties on P1 ∖ {0,1,∞}, and then, using the translation discussion in § 9, on P1 ∖ {0,4,∞} as well, where the point y = 4 should be though of as an elliptic point of order 2. In terms of local systems on an orbifold, the proper way to think of these domains is as the modular curves Y (2) in the coordinate x = λ, and respectively, Y0(2) in the coordinate y = x2/(x − 1) = λ2/(λ − 1) = h.

- 10.1. Five functions of type [1,...,n]2 on P1 ∖ {0,1,∞}. There are four obvious Q(x)-linearly independent G-functions we can write down on P1 ∖ {0,1,∞}


with denominator type τ = [1,2,3,...,n]2. Namely: A1(x) = 1,

- A2(x) = −log(1 − x) =

∞

n=1

xn n

,

- A3(x) = log2(1 − x) =


∞

xn n

n=1

∞

xn n2

A4(x) = Li2(x) =

.

n=1

2

,

(10.1.1)

Clearly A2(x) additionally has type τ = [1,2,3,...,n], and A3(x) has denominator type [1,2,...,n][1,2,...,n/2]. These functions are linearly independent over Q(x). Using symmetrizations, we also obtain 4 linearly independent functions over Q(y). These can be given explicitly as follows:

- B1(y) = 1,
- B2(y) =

∞

n=2

2yn ·

(n − 2)!n! (2n)!

= 2y − 2 y(4 − y)arcsin

√y 2

- B3(y) =

∞

n=1

yn ·

(n − 1)!2 (2n)!

= 2arcsin(√y/2)2

- B4(y) = Sym−Li2(y) = x −


x x − 1

x x − 1

Li2(x) − Li2

√y 2

arcsin

= − 2 y(4 − y)

y

∞

n

yn+1 16n

2n − 2k n − k

2k k

1 (2k − 1)(2n − 2k + 1)2

= 4 ·

n=0

k=0

4y2 9

31y3 900

389y4 88200

= − 4y +

+

+

+ ....

(10.1.2)

These functions all have denominator type subsumed by [1,2,...,2n]2 (for a more precise description, see Lemma 10.2.2 and Remark 10.2.3).

We spent a possibly embarrassing period of time believing that the four functions A1(x),...,A4(x) spanned the Q(x)-vector space of functions on P1∖{0,1,∞} with denominator type τ = [1,2,...,n]2. However, there is also a fifth function one can write down. It arises more naturally in the Q(y)-domain, namely as

∞

B5(y) =

n=1

(n − 1)!2 (2n − 1)! · (2n − 1)

yn ·

= y · 3F2

1/2 1 1 3/2 3/2

;

y 4

. (10.1.3)

The function B5(y) arises in Nesterenko’s approximations [Nes16] to Catalan’s constant G = L(2,χ−4) [Cat1882] in association with the equality

B5(4) = 8G (10.1.4)

due to Nielsen [Nie1909, page 166]. Here B5(y) is of type [1,2,3,...,2n]2 (and even somewhat better than this, see Lemma 10.2.2). One can easily define a corresponding function

1/2 1 1 3/2 3/2

1 4

x x − 1

A5(x) = J(x) = x · 3F2

;

x +

(10.1.5)

on P1 ∖ {0,1,∞} with denominator type τ = [1,2,3,...,n]2, which we originally missed! If

d2 dx2

d dx

L = 2x(1 − x)2

+ (2 − x)(1 − x)

+ 1, then LJ(x) = 2 − 2x. We also see that

dJ(x)

dx − xJ(x) = 2(1 − x)log(1 − x). (10.1.6) From the differential equation we see that J(x) is defined on P1∖{0,1,∞}. The

2x(x − 1)

solutions to the homogenous differential equation L(F) = 0 are given by A(x) = √1 − x,

1 + √1 − x 1 −

B(x) = √1 − x · arctanh(√1 − x) =

√1 − x · log

- 1

- 2 ·


√1 − x

.

Using the method of variation of parameters, an explicit solution to the ODE is given by H(x) defined as follows: 2√1 − x·arctanh(√1 − x)log(−1+x)−2√1 − x −Li2 −

√1 − x + Li2 √1 − x ,

and, having made suitable choices for the various analytic continuations of these terms, one can write

π2 2

J(x) = H(x) − 2πiB(x) +

A(x).

In retrospect, an easier (if equivalent) way to write a new Q(x)-linearly independent function (that gives the same span as J(x)) while remaining entirely on P1 ∖ {0,1,∞} is to consider the integral:

x

log(1 − t) t√1 − t

1 √1 − x

dt. (10.1.7)

0

What is surprising in this formulation is the unexpected lack of extra powers of 2 in the denominators of the Taylor series expansion of (10.1.7). While the individual

factors 1/√1 − x and log(1x√1−−xx)dx have 2-adic convergence discs |x|2 &lt; 1/4 at x = 0, their product overconverges to the full unit open 2-adic disc |x|2 &lt; 1.

- Remark 10.1.8. One can prove that the k ∈ N&gt;0 for which the Taylor series of 1


logk−1(1 − x) x√1 − x

√1 − x

dx (10.1.9)

converges on the 2-adic unit disc |x|2 &lt; 1 are exactly the positive even integers, and that for these k, the Taylor expansion belongs to

∞

logk−1(1 − x) x√1 − x

xn [1,...,n]k

1 √1 − x

dx ∈

## Z.

Jk(x) :=

n=1

This defines a sequence J2,J4,J6,... (with J2 = J) of G-functions holonomic on

- P1 ∖{0,1,∞}, of denominator types xn/[1,...,n]∗, and independent over the multiple polylogarithm ring § 10.3. △


- 10.2. Added integrations. We define two more functions B6(y) and B7(y) as follows:

- B6(y) =

B3(y) y

dy =

2arcsin(√y/2)2 y

dy =

∞

n=1

yn ·

(n − 1)!2 n(2n)!

,

- B7(y) =


B4(y) y

dy.

(10.2.1)

We have:

- Lemma 10.2.2. The denominator types of Bi(y) for i = 1,...7, as defined in equations (10.1.2), (10.1.3), and (10.2.1) are as follows:


- (1) B1(y) has trivial denominator type.
- (2) B2(y) has denominator type [1,2,,...,2n].
- (3) B3(y) has denominator type [1,2,...,2n]n.
- (4) B4(y) has denominator type [1,2,,...,2n]2.
- (5) B5(y) has denominator type [1,2,,...,2n](2n − 1), and thus in particular of denominator type [1,2,...,2n]2.
- (6) B6(y) has denominator type [1,2,...,2n]n2, and thus in particular of denominator type [1,...,n][1,...,2n]n, and a fortiori [1,2,...,2n]2n.
- (7) B7(y) has denominator type [1,2,,...,2n]2n.


Proof. This follows in the case of B4(y) from Lemma 9.0.3, and in the case of B7(y) from direct integration from the n = 4 case. For the remainder, it follows by direct computation since there is an explicit expression in terms of factorials for the general coefficient. □

- Remark 10.2.3. In fact the denominators of these functions have a somewhat


better type, namely the [1,...,2n] can be relaxed to n(n − 1) 2nn . In practice this means that the prime product 2n/3&lt;p&lt;n p is absent from the [1,...,2n] part of these denominators. This remark seems to not make any improvement in the setup for Theorem A, but the possibility of canceling prime products could be useful to exploit in other contexts. △

We shall prove in § 12 that the seven functions Bi(y) are linearly independent over Q(y).

- 10.3. The multiple polylogarithm ring. (This section is more of an extended aside and can be omitted on first reading.) Over P1 ∖ {0,1,∞}, a basic construction of G-functions of type [1,...,n]• is supplied by the single variable multiple polylogarithm functions


### xn

1

. (10.3.1)

Lik

1,...,kd(x) =

### 2 ···nk

### nk

1 nk

d

1

2

d

n1&gt;n2&gt;...&gt;nd

Of these, the following eight functions form a maximal Q(x)-linearly independent set with type n[1,...,n]2:

1, Li1, Li1,1, Li2, Li1,1,1, Li1 · Li2, Li1,2, Li3. (10.3.2)

In Remark 10.1.8, we found that the multiple polylogarithms do not exhaust all the P1 ∖ {0,1,∞} functions of the type [1,...,n]•, and in particular, that we can add to (10.3.2) a ninth independent function (10.1.7) of the [1,...,n]2 type. By symmetrization, these nine Q(x)-linearly independent functions go to nine Q(y)linearly independent functions on P1 ∖ {0,4,∞} with Z/2 local monodromies at the elliptic point y = 4. However, whereas in Lemma 9.0.3 we proved that the two symmetrization operations F(x) ⇝ F±(y) take the type [1,...,n]σ to the type [1,...,2n]σ, an examination of the polynomials (9.0.7) of the proof reveals that the plus symmetrization F+ takes the integrated type n[1,...,n]σ to the integrated type n[1,...,2n]σ, but the minus symmetrization F− spoils the integrated type n[1,...,n]σ into [1,...,2n]σ+1. This is why, as it turns out, the nine Q(x)-independent functions of type n[1,...,n]2 on P1 ∖ {0,1,∞} go to only seven Q(y)-independent functions of type n[1,...,2n]2: the above Bi(y). A similar remark shall apply to § 12.1, where under a supposed Q-linear dependency among 1,ζ(2),L(2,χ−3) we would get as many as 17 independent functions over x ∈ P1 ∖ {0,1/9,−1/8,1,∞} with the integrated type n[1,...,n]2 and holomorphic at {0,1/9,−1/8} (only the above-listed nine of which really exist), but only 14 of the symmetrizations (seven of them genuine) have the corresponding integrated type n[1,...,2n]2.

One of the key ideas in our paper is that while — as explained in Basic Remark 9.0.20 — our holonomy bounds are equivalent for the data (φ; [1,...,bn]) := λ2/(λ − 1),[1,...,2n]2 and (φ; [1,...,bn]) := λ,[1,...,n]2 , the integrated

type

(φ; ne[1,...,bn]) := λ2/(λ − 1),n[1,...,2n]2 yields significantly better bounds than the integrated type

(φ; ne[1,...,bn]) := λ,n[1,...,n]2 ;

so much so that the 14 functions in the former type turn out to be a far stronger constraint than the 17 functions in the latter type. We elaborate on this comparison in our next remark.

- Remark 10.3.3. (This remark is best appreciated after reading the entire proof of Theorem A, although it still makes the most sense to place it in this section.) The above 17 functions of denominator type n[1,...,n]2 fit into the following refined denominators scheme in Theorem 6.0.2:


b :=

0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1

t

and the integrations vector

e := (0,1,1,1,1,1,1,1;0;0,0,0,0,1,1,1,1).

The first eight entries here are indexed by the row (10.3.2), in precisely this order, where, in view of the term maxi(ei) in the definition (6.0.5) of τ♯, we opt to subsume Li2 into the type n[1,...,n] and Li3 into the type n[1,...,n]2. The ninth entry is the function (10.1.7). Finally, writing H(x) ∈ Q x for the function in

Proposition 11.1.8 below, the eight last entries are the fictive functions H(x), H′(x), H

x x − 1

x x − 1

, H′

,

H x− x1 − H(0) x

H(x) − H(0) x

dx,

dx,

H x− x1 − H(0) x − 1

H(x) − H(0) x − 1

dx,

dx,

which turn out to be Q(x)-linearly independent and holonomic on P1∖{0,1/9,−1/8,1,∞}.

Recall that τ(b;e) = τ♭(b) + τ♯(e) is built out of two pieces. For these denominator types, we calculate

(1 + 3) · 0 + (5 + 7) · 1 + (9 + 11 + 13 + ... + 33) · 2 172

τ♭(b) =

558 289

= 1.93079584...

=

which improves over the crude main denominator cap σ = 2. The value for τ♭(b) we obtain here is even better than the corresponding value 191/49 = 2·1.948979... that we will use in § 13; for here we can further exploit the special integrated type n of Li1 = dx/(x − 1). But for the other piece τ♯(e) of τ(b;e) we get

τ♯(e) = 83711/242760 = 0.34483...,

with the optimal ξ in (6.0.5) being a certain short interval containing the choice ξ = 57/40. In total here,

τ(b;e) = 558/289 + 83711/242760 = 552431/242760 = 2.275626....

This is very much inferior to the value 16603/3920 = 2 · 2.1173... in (13.0.6), and the three additional functions are not nearly enough to compensate, as we now explain.

To look into the numerics of the holonomy quotients, we can choose the map φ as the optimal map of the form

φ(z) := λ(G(z)), G : (D,0) → (D,0), φ′(0) = 16G′(0),

where concretely G can be (for example) the Riemann mapping for the topological disc inside D constrained by any simple closed contour that encircles the origin, precisely like the contours we study in § A. To be admissible, the contour must not enclose any of the non-real fiber points in λ−1(1/9) and λ−1(−1/8), but let us even ignore this point since it will only make the numerics worse. Then the holonomy bound, which would have to compare to m = 17, is by the quotient

T2 log |φ(z) − φ(w)|µHaar(z)µHaar(w)

. (10.3.4)

log 16 + log |G′(0)| − 242760552431

Using a (lightly) optimized choice Gob(0.92,110,23) from the gobble contours defined in § A.2, we find that |G′(0)| = 0.9163768... and the quotient (10.3.4) comes out to approximately 22.7527, a rather long distance from the requisite threshold of 17. △

- 10.3.5. Perspective on Theorems A and C. This is why we shall henceforth stick

with the type n[1,...,2n]2 functions fi(y) (such as the above Bi(y)), holonomic with singularities at y = ∞, at y = 4 with a Z/2 local monodromy, and with all other singularities being overconvergent for the fi(y), and close enough to 0. In the application to Theorems A and C, these latter “overconvergent” singularities turn out to be {0,−1/72}, as we find out in the next section. Armed with Theorem 6.0.2, we will find in § 13 that these singularities {0,−1/72} are indeed close enough to 0, and that a holonomy bound smaller than 14 can fortuitously be reached: proving that such 14 independent functions cannot simultaneously exist. Ultimately, this contradicts the supposed Q-linear dependency among 1,ζ(2), and L(2,χ−3), where as many as 7 of the 14 functions arise from any such linear relationship via Lemma 12.1.1.

11. Zagier’s sequences A and C

- 11.1. Definitions and basic properties. In this section, we construct a number of holonomic functions converging on the unit disc and extending to holomorphic functions on the universal cover of P1 ∖ {0,1/9,−1/8,1,∞}, and also on the universal cover of (the orbifold/stack) P1 ∖ {0,−1/72,4,∞} where y = 4 is an elliptic point of order 2. Under the hypothesis that there is a Q-linear relation between 1,


ζ(2), and L(2,χ−3), these functions would have rational coefficients and bounded denominator growth. These constructions all come — in a form very close to what is presented here — from a paper of Zagier [Zag09], but the sequences themselves were certainly considered before then in similar contexts, including in particular in [SB85], and the arguments required to prove the required identities were first observed by Beukers [Beu87]. They arise more or less as solutions to Picard–Fuchs equations associated to modular curves with precisely four cusps. The observation that certain linear combinations of solutions in Q x whose coefficients are interesting periods are overconvergent (that is, extend analytically across the singular point of the ODE closest to x = 0) was exploited by Beukers [Beu87] to give a reinterpretation of Ap´ery’s original proof that ζ(2) and ζ(3) are irrational. As Zagier notes, however, the particular functions we consider (associated to the sequences A and C in the notation of [Zag09]) — while giving sequences which converge to both ζ(2) and L(2,χ−3) — “do not converge quickly enough to yield the irrationality of the limit” ([Zag09, p. 360]). To be precise, these simultaneous approximations un/qn → L(2,χ−3),vn/qn → ζ(2) converge at the rate qn−c where c = log 9 2+log 9 = 0.52349..., whereas, in the classical scheme for irrationality proofs, an exponent c &gt; 1 would be required. And yet, these functions are precisely the required input in our method to prove the desired irrationality results, by exploiting not simply the convergence properties of these functions on the unit disc |x| &lt; 1, but also their analytic continuations beyond the boundary point x = 1.

The following is standard, and can also be read off from [Zag09, Table 3, p. 357]:

## Lemma 11.1.1. The function

∞

(1 − qn)4(1 − q6n)8 (1 − q2n)8(1 − q3n)4

= q − 4q2 + 10q3 + ... (11.1.2)

x = q

n=1

with q = e2πiτ defines a uniformization map x : Y0(6) = H/Γ0(6) → P1 ∖ {0,1/9,1,∞}

taking the Γ0(6) cusps τ = i∞,0,1/3,1/2 to the respective cusps x = 0,1/9,1,∞. Note that one can formally invert this power series and write q = x + 4x2 + 22x3 + ... ∈ Z x . (11.1.3)

It follows that any power series in Z q can be written formally as a power series in Z x , and any power series in Q q can be written formally as a power series in Q x . Let

χ−3(n) = −3

n be the unique primitive character of conductor 3. Consider the theta function of the Eisenstein lattice Z[ζ3]:

2+mn+n2.

qm

θ−3(τ) :=

m,n∈Z

This is a weight one modular form of level Γ0(3), and incidentally also an Eisenstein series

 

 qn ∈ M1(Γ0(3),χ−3).

∞

χ−3(n)

θ−3(τ) = 1 + 6

n=1

d|n

On Γ0(6), we get the weight one Eisenstein series A :=

∞

∞

χ−3(n)qn 1 − qn

χ−3(n)q2n 1 − q2n

θ−3(τ) + θ−3(2τ) 2

= 1 + 3

+ 3

n=1

n=1

= 1 + 3q + 3q2 + 3q3 + ... ∈ M1(Γ0(6),χ−3). Further we have these weight three Eisenstein series in M3(Γ0(6),χ−3):

 

 qn

∞

(−1)d−1χ−3(n/d)d2

n=1

d|n

and

 

 qn −

 

 q2n.

∞

∞

χ−3(d)d2

χ−3(d)d2

n=1

n=1

d|n

d|n

Let us write them respectively as θ2B and θ2C, where θ = (2πi)−1d/dτ = qd/dq, and the Eichler integrals B and C compute to the following:

- B =

∞

n=1

 

d|n

(−1)d−1χ−3(n/d)d2

  qn

n2

=

∞

n=1

χ−3(n)qn n2(1 − qn) − 2

∞

n=1

χ−3(n)q2n n2(1 − q2n)

=

∞

n=1

χ−3(n)n−2

qn 1 + qn

= q −

5q2 4

+ q3 −

11q4 16

+

44q5 25

+ ...,

- C =


 

  q2n

 

  qn

∞

∞

1 4

χ−3(d)d2

χ−3(d)d2

n2 −

n2

n=1

n=1

d|n

d|n

∞

- 24q5

- 25


q3 9

1 4

+ q4 −

χ−3(n) 4Li2(qn) − Li2(q2n) = q − q2 +

=

+ ...

n=1

These formulas make it plain38 that limq→1 B = 12L(2,χ−3) and limq→1 C = 14ζ(2). Moreover, by canceling modularity factors in the opposite weights 1 and −1 (the

latter coming from basic properties [Wei77] of Eichler integrals), the forms A(B − 1 2L(2,χ−3)) and A(C − 14ζ(2)) have a weight zero symmetry around the Γ0(6) cusp τ = 0. Expressing these two products in the Hauptmodul coordinate x leads to

holonomic functions on Y0(6) ∼= P1∖{0,1/9,1,∞} (see, for example, [KZ01, § 2.3]) which are overconvergent at x = 1/9, and such that the coefficients of the factors

AB and AC in Q x give rise to simultaneous Ap´ery limits 12L(2,χ−3) and 14ζ(2) when compared to the coefficients of A (also considered as a function of x). This

is Beukers’s framework [Beu87] for irrationality proofs. Our next lemma collects these remarks with indications on how to read them off from [Zag09].

- Lemma 11.1.4. Define power series HA(x), HB(x), and HC(x) in terms of the following formulas:


HC(x) HA(x)

HB(x) HA(x)

= C(q), where x = x(q) is as in Equation 11.1.2, so

= B(q),

HA(x) = A(q),

- HA(x) = 1 + 3x + 15x2 + 93x3 + ... = anxn,
- HB(x) = x +

23x2 4

+

145x3 4

+

3993x4 16

+ ... = bnxn,

- HC(x) = x + 6x2 +


343x3 9

788x4 3

+ ... = cnxn. Then:

+

- (1) The functions HA(x), HB(x), HC(x) are multivalued holonomic functions on P1 ∖{0,1/9,1,∞}; that is, they extend to holomorphic functions on the universal cover.
- (2) We have an ∈ Z and [1,2,...,n]2bn,[1,2,...,n]2cn ∈ Z.
- (3) The radius of convergence of HA(x), HB(x), and HC(x) is R = 1/9. However, any linear combination of the following two functions:


L(2,χ−3) 2

ζ(2) 4

HB(x) −

HA(x), HC(x) −

HA(x) has radius of convergence R = 1, where

∞

∞

π2 6

χ−3(n) n2

1 n2

, ζ(2) =

=

.

L(2,χ−3) =

n=1

n=1

Proof. This result follows from [Zag09, Table 3] and [Zag09, Table 5] (using an argument previously used by Beukers [Beu87]). To orient the reader, note that the sequence an is none other than Zagier’s sequence C from [Zag09]. Namely, there is an equality

n

2 2k k

n k

an =

,

k=0

38We have Li2(1) = ζ(2), and the Ces`aro regularization ∞n=1 χ−3(n) := 1/3 out of the average of the partial sums 1, 0, 0, 1, 0, 0, 1, 0, 0, . . . is the relevant interpretation in this context. This calculation and heuristic are readily made rigorous after an Abel summation.

and an satisfies the recurrence (n + 1)2an+1 − An(n + 1)an + Bn2an−1 = λan (11.1.5)

for all n ([Zag09, Equation (3)]). Moreover, bn satisfies the same recurrence (11.1.5) for all n ̸= 0. In particular, the facts above concerning HA(x) and HB(x) are explained in §6 of [Zag09]. On the other hand, cn satisfies the recurrence

(n + 1)2cn+1 − An(n + 1)cn + Bn2cn−1 = 1 + λcn (11.1.6)

for all n ≥ 0. While this sequence is not explicitly in [Zag09], it is a disguised form of Zagier’s sequence A. More precisely, if one defines the functions

- GA(x) =

1 1 + x · HA

x x + 1

= 1 + 2x + 10x2 + 56x3 + ...

- GB(x) =

1 1 + x · HB

x x + 1

= x +

15x2 4

+ 22x3 + ...

- GC(x) =


1 1 + x · HC

x x + 1

208x3 9

= x + 4x2 +

+ ...

(11.1.7)

then the coefficients of GA(x) are exactly Zagier’s sequence A, that is, they satisfy equation (11.1.5) except now for the values (A,B,λ) = (7,−8,2), and the coefficients of GC(x) now satisfy the same recurrence for n &gt; 0. This can be easily proved by showing that both functions satisfy the same ODE and then checking that the first few coefficients are in agreement. □

Using this, we deduce the following:

Proposition 11.1.8. Suppose there exists a Q-linear relationship between 1, ζ(2), and L(2,χ−3), namely, suppose that

a + b · L(2,χ−3)/2 + c · ζ(2)/4 = 0 for rational numbers a, b, and c. Let

H(x) := aHA(x) + bHB(x) + cHC(x)

L(2,χ−3) 2

HA(x) + c HC(x) −

= b HB(x) −

ζ(2) 4

HA(x) .

(11.1.9)

Then H(x) ∈ Q x with denominators of shape [1,2,...,n]2, and H(x) satisfies the ODE

c 1 − x

x(1 − x)(1 − 9x)y′′ + (1 − 20x + 27x2)y′ + 3(−1 + 3x)y = b +

(11.1.10)

Proof. The rationality claims were established above. Either from equation (11.1.5 and (11.1.6) or more directly using the definitions in terms of Eichler integrals following [Beu87], one verifies that y = H(x) satisfies the given differential equation.

□

Remark 11.1.11. In [Beu79], Beukers gave alternate proofs of the irrationality of ζ(2) and ζ(3) in terms of multiple integrals. For example, Ap´ery’s approximations to ζ(2) were seen to be coming directly from the integral

tn(1 − t)nsn(1 − s)n (1 − st)n+1

dsdt, (11.1.12)

[0,1]2

when evaluated as an − bnζ(2). We note that the approximations to L(2,χ−3) and ζ(2) considered here (and in [Zag09]) can also be viewed in the same way. In particular, one can easily verify (either by hand using a little effort or by using [AZ90] without any effort) the identities:

∞

xn

L(2,χ−3)HA(x) − 2HB(x) =

n=0

and

ζ(2)GA(x) − 4GC(x) =

One easily finds that

∞

xn(−1)n

n=0

9nsntn(1 − s3)n(1 − t3)n (1 + st + s2t2)2n+1

dsdt, (11.1.13)

[0,1]2

(1 − s2)n(1 − t2)n (1 − st)n+1

dsdt. (11.1.14)

[0,1]2

9st(1 − s3)(1 − t3) (1 + st + s2t2)2

(1 − s2)(1 − t2) 1 − st

= 1, (11.1.15)

max

= 1, max

[0,1]2

[0,1]2

the maxima being obtained at s = t = 1/2 in the first case and s = t = 0 in the second. It follows that the integrals are all bounded by 1 which gives a transparent proof that the functions H(x) considered in Proposition 11.1.8 overconverge beyond the singularity at x = 1/9 to the entire unit disc.

We can also evaluate the geometric series to express the integral formula (11.1.13)

- as


1 + st + s2t2 (1 + st + s2t2)2 − 9st(1 − t3)(1 − s3)x

L(2,χ−3)HA(x) − 2HB(x) =

dsdt.

[0,1]2

(11.1.16) By (11.1.15), this formula represents the function L(2,χ−3)HA(x) − 2HB(x) as a continuous integral of a family of (rational, as it happens) functions fs,t(x) ∈ O (C ∖ [1,∞)) holomorphic on C ∖ [1,∞). The property of being a holomorphic function over a complex domain is inherited by any continuous integration over a parameter (s,t) ∈ [0,1]2, and so the integral representation makes equally transparent the analyticity of (11.1.16) on C ∖ [1,∞). This is Zudilin’s point of view in [Zud17]. △

- Remark 11.1.17. These integral representations, and especially (11.1.16), may also be compared to Zudilin’s [Zud03, Riv06, Nes16]


L(2,χ−4)U(x) − V (x) :=

∞

= −

n=0

dsdt (s − s2)(t − t2) · 1 − st − (s − s2)(t − t2)x

[0,1]2

(s − s2)n−1/2(t − t2)n−1/2 (1 − st)n+1

xn

dsdt

[0,1]2

giving rational approximants to Catalan’s constant G = L(2,χ−4). In this instance, the integrand peak rate is

max

[0,1]2

(s − s2)(t − t2) 1 − st

=

1 + √5 2

−5

,

√5 2

5

and indeed the singularities of the linear ODE are at 0, 1±

, and ∞: precisely the same as for Ap´ery’s approximants to ζ(2). Unfortunately, due to the halfintegral exponents in this integral representation, the denominators in these rational approximations are as big as 16n[1,...,2n]2.

A different holonomic sequence of rational approximants to G was given by case E in [Zag09], where the ODE singularities are {0,1/8;1/4,∞} (the first two of which are overconvergent), and the denominator types are [1,...,n]2.

√5 2

5

Since e2 &gt; 16 · (1/4) and e4 &gt; 1+

(by a wide margin!), this definitely precludes an approach to the irrationality of the Catalan constant by our method using either of these particular families of rational approximants, unless some completely new idea is discovered. △

- 11.2. The symmetrization of H(x). Let a, b, and c be complex numbers such that


a + b · L(2,χ−3)/2 + c · ζ(2)/4 = 0. Then we may define H(x) ∈ C x as in equation (11.1.9). If we additionally assume that 1, π2, and L(2,χ−3) are linearly dependent over Q, then we can choose a, b, and c to be rational, although the arguments of this section will not require this hypothesis.

We now let G(y) be the symmetrization of H(x):

Definition 11.2.1. Let G(y) = Sym+H(x) as defined in equation (9.0.9), so

x

x − 1 ∈ C y , and let GA(x) = Sym+HA(x), so

G(y) = H(x) + H

x x − 1 ∈ Z y .

GA(y) = HA(x) + HA

Note that GA(y) = 2−27y+1014y2 −49536y3 +...; the function GA(y) satisfies an order 4 ODE

3

ci(y)G(Ai)(y) = 0

i=0

which we give explicitly later in equation (12.1.5). The span of GA(y) and its derivatives generates, over Q(x), the space spanned by HA(x) and HA(x/(x − 1)) and their derivatives (which are both vector spaces of dimension 4). By Lemma 9.0.3 (2), we immediately have the following:

- Lemma 11.2.2. If a,b,c ∈ Q, then G(y) has denominator type [1,2,...,2n]2.


12. Functional Linear Independence

Let Ai(x) ∈ Q x be a collection of holomorphic functions functions on P1 ∖ S for some finite set S. (In our situation, they will all be Siegel G-functions.) Suppose we wish to prove that the Ai(x) are linearly independent over Q(x) or C(x). One strategy is as follows. Let γ be a path in C; for example, take a path starting

- at x = 0, avoiding other points in S, and then returning to 0. The functions Ai(x) can be analytically continued along γ, and as we return to x = 0 we obtain a sequence of functions Ai(x) which may now have singularities at x = 0. Certainly


any polynomial relationship between the Ai(x) extends to (the same) polynomial relationship between the Ai(x), and hence also to a polynomial relationship between the Ai(x)−Ai(x), which can sometimes be useful. But we can alternatively consider any identity between the Ai(x) modulo functions which are holomorphic at 0. What may (and often does) happen in principle is that this reduces a linear relationship between a large number of functions to a smaller number of functions, and one can hope to employ some form of inductive strategy to establish full linear independence. A typical example is as follows: Suppose that the path γ starts at 0 ∈ S and is a simple loop around a single point 1 ∈ S. Then, if a proper subset of the functions Ai(x) are actually holomorphic at x = 1, the corresponding Ai(x) vanish modulo holomorphic functions, and we obtain a corresponding linear relationship between the Ai(x) with fewer terms. A basic example of this is as follows. Suppose that

A1(x) = 1, A2(x) = log(1 − x), A3(x) = Li2(x). After a suitably oriented loop around zero, we have

A1(x) = 1, A2(x) = log(1 − x) + 2πi, A3(x) = Li2(x) + 2πilog(x). Now, modulo holomorphic functions at zero, we obtain a linear relationship between the three functions 0, 0, and 2πilog(x). Clearly this forces the coefficient of A3(x) to be zero, and reduces us to showing that A1(x) and A2(x) are linearly independent because log(1 − x) is not a rational function. We will use this strategy a number of times below. Note that another argument in this case would be to consider the functions Ai(x)−Ai(x) which reduces the problem to the C(x)-linear independence of 1 and log x.

- Lemma 12.0.1. The seven functions Bi(y) for i = 1,...,7 defined in Section 10 in equations (10.1.2), (10.1.3), and (10.2.1) respectively are linearly independent over C(y).


Proof. We first of all note that the Bi(y) are all elements of Q y . Therefore any linear dependency over C(y) upgrades to one over Q(y), and so it suffices to prove the result over Q(y).

We begin by proving the linear independence of the Bi(y) for i = 1,...,5. By Lemma 9.0.3, it suffices to prove the linear independence of the 5-functions 1, log(1 − x), log2(1 − x), Li2(x), and and J(x) of equation (10.1.5) over Q(x). Certainly 1, log(1 − x), and log2(1 − x) are independent since log(1 − x) is transcendental over Q(x). These three functions are also defined on P1 ∖ {1,∞} which distinguishes then from Li2(x) — take a path γ from 0 which winds around x = 1, then winds around x = 0, then winds (in the opposite way) around x = 1, and returns to zero (as in Figure 12.0.7). The first three functions will be invariant, but Li2(x) has non-trivial monodromy on this path. So Li2(x) is independent of these previous functions. Now suppose that J(x) was a Q(x)-linear combination of 1,log(1 − x),log2(1 − x),Li2(x). If the coefficient of Li2(x) was nontrivial, then, after scaling, we may assume that it is 1. But now by differentiation, and using the ODE 10.1.6 for J(x), we obtain a new relation over Q(x) with 1,log(1 − x),log2(1 − x), and J(x) only (with a non-trivial coefficient of J(x) because of the ODE). But J(x) also has non-trivial monodromy over the path γ, so we conclude as for Li2(x) above. Now let us return to the P1 ∖ {0,4,∞} domain

and consider the functions B6(y) and B7(y). Recall that:

B3(y) y

B4(y) y

B6(y) =

dy. Using the derivation formula

dy, B7(y) =

d dy

A(y) F(y)dy = A′(y) F(y)dy + A(y)F(y), (12.0.2)

we can firstly assume that the coefficients of our linear relation in Q(y) are polynomials, and then by differentiation reduce to an equality of the form

a0

B3(y) y

dy + a1

B4(y) y

dy =

5

bi(y)Bi(y), (12.0.3)

i=1

where now a0 and a1 are constants which are not both zero and bi(y) ∈ Q(y). We note the

d dy

B2(y) = (2 − y)B2(y) + y2,

y(4 − y)

d dy

y(4 − y)

B3(y) = − B2(y) + 2y,

(12.0.4)

d dy

B4(y) = (2 − y)B4(y) + (4 − y)B2(y) − 2y(4 − y),

y(4 − y)

d dy

2y(4 − y)

B5(y) = (4 − y)B5(y) − 2B2(y) + 4y),

But now let us differentiate (12.0.3) to get

5

B4(y) y

B3(y) y

bi(y)Bi′(y) + b′i(y)Bi(y). (12.0.5)

+ a1

=

a0

i=1

We see from equation (12.0.4) and equating the coefficients of B4(y) and B3(y) respectively (and using the linear independence of Bi(y) for i = 1,...,5 that

- a0

y

= b′3(y),

- a1


(12.0.6)

(2 − y) y(4 − y)

= b′4(y) +

b4(y).

y

From the former equation we get (up to constant) b3(y) = a0 log(y),

which, since b3(y) ∈ Q(y), can only happen if a0 = 0. We may also write the latter equation as

a1 y(4 − y) y

d dy

b3(y) y(4 − y)

=

But the integral of the left-hand side is not algebraic (if a1 ̸= 0) but the integral of the right-hand side is, so once more this can only happen when a1 = 0, and the linear independence is established. □

δ β

0 α 1

Figure 12.0.7. The path γ = α−1β−1δβα

- 12.1. Linear Independence of pure functions and Zagier functions. Recall from Definition 11.2.1 that


x x − 1

G(x) = H(x) + H

. We also let

x

x − 1 ∈ Z x , which is a homogenous solution to a degree 4 ODE (given explicitly in equation (12.1.5) below). Our final functional linear independence result is as follows:

GA(x) = HA(x) + HA

Lemma 12.1.1 (14 functions). The seven functions

G(y) − G(0) − G′(0)y y2

G(y) − G(0) y

G(y)dy,

dy,

dy, G(y),G′(y),G′′(y),G′′′(y),

together with the seven functions Bi(y) for i = 1,...,7, are linearly independent over C(y).

- Remark 12.1.2. It is easy enough to discover Lemma 12.1.1 experimentally. A


collection of power series Ai(x) which satisfy a linear relation over C(y) also satisfy a linear relation with coefficients in C[y], and thus with coefficients which are polynomials of degree ≤ D for some D ∈ N&gt;0. But the question as to whether there exists such a relation for any given D is equivalent to the vanishing of the determinant of an explicitly computable matrix. Once one establishes that there are no such linear relations for D of moderate size (say D = 20), one is sufficiently convinced the result is true and then one writes down a proof. We admit that this is how we arrived at both Lemma 12.1.1 and Lemma 14.3.1, even though there is most likely a higher level proof which better explains the precise numerology. See also Remark 12.1.12. △

Proof. Since the Bi(y) are linearly independent by Lemma 12.0.1, any dependence must include at least one of the terms above with a non-zero coefficient. Let γ denote a path which first traverses 4, then −1/72, then 4 in the opposite direction, and then back to 0. The function G(y) is replaced by G(y), which is a solution to the same non-homogenous differential equation at G(y). On the other hand,

the functions Bn(y) = Bn(y) remain invariant Since G(y) ̸= G(y), we obtain an equivalent relation between the functions

G(y) − G(0) − G′(0)y y2

G(y) − G(0) y

dy, G(y), G′(y), G′′(y), G′′′(y)

G(y)dy,

dy,

and the Bi(y) with the same coefficients. Hence, with ∆ = G(y) − G(y), we obtain a non-zero C(y)-linear relationship between the seven functions

∆(y)dy,

∆(y) y

dy,

∆(y) y2

dy,∆(y),∆′(y),∆′′(y),∆′′′(y)

But ∆(y) is now a homogenous solution to the corresponding degree 4 ODE which is irreducible, and so by replacing ∆(y) by its translates under elements of the monodromy group π1(P1 ∖ {0,−1/72,4,∞}), we deduce that the corresponding linear relation must hold for any such ∆(y), including in particular the holomorphic solution ∆(y) = GA(y).

Assume such a linear relation exists. After scaling, we may assume that the coefficients lie in C(y) Using (12.0.2) again:

d dy

A(y) F(y)dy = A′(y) F(y)dy + A(y)F(y), (12.1.3)

after repeated differentiation we may assume that the coefficients of the three integral terms are all constants, and that at least one is non-zero. Hence there exists a relation

a0 GA(y)dy + a−1

GA(y) y

dy + a−2

GA(y) y2

dy =

3

bi(y)GA(i)(y). (12.1.4)

i=0

Note that we cannot insist that the bi(y) ∈ C[y], for two reasons. First is that the derivative terms from the integrals involve GA(y) divided by powers of y. But also when differentiating G(3)A (y) we obtain G(4)A (y), and to write this in terms of lower order derivatives in G(Ai)(y) we need to divide by the leading term in the differential equation. In fact, GA(x) satisfies the ODE

4

ci(y)G(Ai)(y) = 0,

i=0

where ci(y) are defined as follows: c0(y) = − 18(3 + 126y − 712y2 + 360y3), c1(y) = 2(−2 − 2761y + 141632y2 − 280328y3 + 176412y4 − 95616y5 + 20736y6), c2(y) = 2y(−34 − 6353y + 690355y2 − 1065613y3 + 867876y4 − 438336y5 + 72576y6), c3(y) = 2(−4 + y)y2(10 + 204y − 118195y2 + 146946y3 − 142848y4 + 41472y5), c4(y) = (−4 + y)2y3(1 + 72y)(−1 + 118y − 122y2 + 144y3).

(12.1.5)

Thus we can assume that bi(y) ∈ C[y,c4(y)−1]. Differentiating equation (12.1.4) one more time gives an identity

3

GA(y) y

GA(y) y2

b′i(y)G(Ai)(y) + bi(y)GA(i+1)(y). (12.1.6) We rewrite (12.1.6) as

a0GA(y) + a−1

=

+ a−2

i=0

GA(y) y

aGA(y) + b

+ c

3

b′i(y)G(Ai)(y) +

=

i=0

3

b′i(y)G(Ai)(y) +

=

i=0

GA(y) y2

3

bi−1(y)G(Ai)(y) + b3(y)G(4)(y),

i=1

3

3

ci(y) c4(y)

bi−1(y)G(Ai)(y) −

b3(y)G(i)(y),

i=1

i=0

and thus we deduce the simultaneous equations

(12.1.7)

c3(y) c4(y)

b′3(y) + b2(y) −

b3(y) = 0,

c2(y) c4(y)

b′2(y) + b1(y) −

b3(y) = 0,

c1(y) c4(y)

b′1(y) + b0(y) −

b3(y) = 0,

c0(y) c4(y)

a−1 y

a−2 y2

b′0(y) −

b3(y) = a0 +

+

,

(12.1.8)

Recall that b3(y) ∈ C[y,c4(y)−1]. Moreover, given b3(y), one can inductively solve for bi for i ∈ {2,1,0} from the equation

ci+1(y) c4(y)

b3(y) − b′i+1(y).

bi(y) =

Our strategy is as follows. Since b3(y) ∈ C(y), we can consider the power series expansion of b3(y) around ∞ and around any point α ∈ C. Then, by considering the final equation, we obtain an explicit bound on the order of any pole of b3(y) at α (note that b3(y) will be holomorphic unless α = ∞ or is a root of c4(y)). But that confines b3(y) to be a rational function such that divisor (b3(y)) + D ≥ 0 for an explicit divisor D supported at the roots of c4(y). This is a finite dimensional (explicitly computable) vector space, and then we can solve for all possible b3(y) using linear algebra. Another way to view this is to think of this system as a (nonhomogenous) ODE in b3(y), and we are computing the (possible) local expansions around any point using the Frobenius method. Explicitly, with α ̸= ∞, and

∞

ri(y − α)i,

b3(y) =

i=N

(with N = Nα and ri− = ri,α, and suppressing the subscript below) then:

- (1) If α = 0, the last equality becomes:


= −1 4

a−1 y

a−2 y2

(3 − N)2(5 − 2N)2rNyN−4 + ...

a0 +

+

- (2) If α = 4, the last equality becomes:

a0 +

a−1 y

+

a−2 y2

= −1 4

(3 − N)(2 − N)(5 − 2N)(3 − 2N)rN(y − 4)N−4 + ...

- (3) If α = −1/72, the last equality becomes:

a0 +

a−1 y

+

a−2 y2

= (3 − N)2(2 − N)(1 − N)rN(y + 1/72)N−4 + ...

- (4) If α is a root β of 144y3 − 122y2 + 118y − 1 = 0, then

a0 +

a−1 y

+

a−2 y2

= (3 − N)(2 − N)(1 − N)(1 + N)rN(y − β)N−4 + ...

- (5) At α → ∞, with


∞

riy−i, we have

b3(y) = yN

i=N

= −1 4

a−1 y

a−2 y2

(3 − N)2(5 − 2N)2rNyN−4 + ... From this we deduce that:

a0 +

+

N0 ≥ 2 N4 ≥ 2

N−1/72 ≥ 1

Nβ ≥ − 1 N∞ ≤ 4.

From this, it follows that

(12.1.9)

y2(y − 4)2(y + 1/72) (144y3 − 122y2 + 118y − 1)

Q(y), (12.1.10) where Q(y) is a polynomial of degree at most 2. However, if we write

b3(y) =

Q(y) = q0 + q1y + q2y2, then we find that

52542464y12q2 + ... 36y2(−1 + 118y − 122y2 + 144y3)4

a−1 y

a−2 y2

a0 +

+

=

(12.1.11)

where the numerator on the right-hand side is a degree 12 polynomial with coefficients linear in Zq0 ⊕ Zq1 ⊕ Zq2. But now by linear algebra one can directly check that there are no choices of the parameters qi to even make the numerator vanish to order (at least) one at a non-zero root of the denominator. Hence no such b3(y) exists, and we are done. □

- Remark 12.1.12. Suppose instead we had tried to prove the (false!) linear independence of the seven functions Bi(y) together with


G(y) − G(0) − G′(0)y y2

G(y) − G(0) y

dy,

dy,

G(y)dy,

G(y) − G(0) − G′(0)y − G′′(0)y2 y3

,dy,G(y),G′(y),G′′(y),G′′′(y),

that is, adding another integral. Then the argument would have proceeded exactly

- as above except now we could only deduce that N0 ≥ 1 rather than N0 ≥ 2. Then, writing

Q(y) =

q−1 y

+ q0 + q1y + q2y2, just as in equation (12.1.11), we would have found that

a0 +

a−1 y

+

a−2 y2

+

a−3 y3

=

52542464y13q2 + ... 36y3(−1 + 118y − 122y2 + 144y3)4

There is now a unique choice of the parameters qi up to scalar which allows us to remove a single factor of the numerator, namely (up to scalar)

Q(y) =

1 y − 278 − 844y − 4644y2.

With this choice of b3(y) as coming from equation (12.1.10), the powers of (144y3− 122y2 + 118y − 1) disappear completely, and we arrive at the equality

a0 +

a−1 y

+

a−2 y2

+

a−3 y3

=

676 9y2

+

2 y3

.

This, of course, does now have solutions. This reflects that there is a linear dependence between these functions. In fact, there is already a C(y)-linear dependence between the functions

GA(y) y2

dy,

GA(y) y3

dy, GA(y), G′A(y), G′′A(y), G′′′A(y), and 1.

Note as another consistency check with the solution a−2 = 676/9 and a−3 = 2, we have (in analogy with equation 12.1.6) that

a0GA(y) + a−1

GA(y) y

+ a−2

GA(y) y2

+ a−3

GA(y) y3

=

676 9

GA(y) y2

+ 2

GA(y) y3

=

4 y3

+

866 9y2 −

68728 3

+ ... with no 1/y term, consistent with it being a derivative of a meromorphic function

- at y = 0. △


13. Proof of the linear independence of 1,ζ(2), and L(2,χ−3)

In this section, we complete the proof of Theorem A using the results of Appendix A. The argument is by a contradiction, by proving that a certain G-function cannot exist. Suppose for the contradiction that there exists a Q-linear relation among the periods 1,ζ(2),L(2,χ−3), which we could write as

a + b · L(2,χ−3)/2 + c · ζ(2)/4 = 0 (13.0.1)

with some rational integers a,b,c ∈ Z, not all zero. Proposition 11.1.8 then constructs a certain G-function H(x) ∈ Q x with denominator type [1,...,n]2 and continuing holonomically on P1 ∖ {0,1/9,1,∞}.

Now § 11.2 converts the G-function H(x) to a G-function G(y) := Sym+H(x) ∈ Q y in the symmetrization coordinate

y := x + x/(x − 1) = x2/(x − 1).

Lemma 11.2.2 shows that the denominator type of G(y) ∈ Q y is [1,...,2n]2. On the other hand, G(y) is holonomic on y ∈ P1 ∖ {0,4,∞,−1/72}, holomorphic on y ∈ C ∖ [4,∞), and with Z/2 local monodromy around y = 4.

We apply Theorem 6.0.2 with the 14 × 2 denominators type array

t

0 2 2 2 2 2 2 2 2 2 2 2 2 2 0 0 0 2 2 2 2 2 2 2 2 2 2 2

b :=

(13.0.2)

and the integrations vector

e := (0,0,1;0,0,0,0,0,0;1,1,1,1,1), taking over in (6.0.9) after replacing the letter x there by the symmetrization letter y := x + x/(x − 1) = x2/(x − 1);

and taking the following ordered list of functions {fi}14i=1, see (10.1.2), (10.1.4), and (10.2.1):

B1(y), B2(y), B3(y); B4(y), B5(y), G(y), G′(y), G′′(y), G′′′(y), B6(y), B7(y), G(y)dy,

G(y) − G(0) − G′(0)y y2

G(y) − G(0) y

dy,

dy.

The Q(y)-linear independence of these 14 functions was proved in Lemma 12.1.1. The denominator types were computed in Lemma 10.2.2. For the integrals, we note that the shift in indexing caused by dividing by powers of y means that these functions are not literally of denominator type n[1,2,...,2n]2 but rather of type n[1,2,...,2n + 3]2; this is not an issue by Remark 6.0.12.

Let us denote by HY0(2) the 14-dimensional Q(y)-linear span of these functions. For the analytic maps φ figuring in the various holonomy bounds we have developed, we take restrictions φ(rz) of the holomorphic mapping φ ∈ O(D) of Lemma A.4.4. From Corollary 9.0.19 used with Σ0Y

0(2) := {−1/72}, Σ1Y

0(2) := ∅, φY

0(2) := φ, and UY

0(2) a sufficiently small open neighborhood of the line segment [−1/72,0], we have the analyticity φ∗HY0(2) ⊂ M(D).

Figure 13.0.3. The ξ ∈ [1.325,3] fragment of the graph of (6ξ + Iξ14(ξ))/98, displaying the interval ξ ∈ [2,13/6] as the identical minimizer.

For the denominator rates, we calculate τ♭(b) =

1 · 0 + (3 + 5) · 2 + (7 + 9 + 11 + 13 + ... + 27) · 4 142

191 49

=

(13.0.4) and, from Figure 13.0.3 which reveals ξ ∈ [2,13/6] to be the identical minimizer,

m

2 m2

ei Iξm(ξ)

τ♯(e) =

min

ξ

ei + max

1≤i≤m

ξ∈[0,m]

i=1

(13.0.5)

6ξ + Iξ14(ξ) 98

12 + I214(2) 98

27 80

= min

=

=

.

ξ∈[0,14]

We obtain τ(b;e) = τ♭(b) + τ♯(e) =

191 49

27 80

16603 3920

+

=

= 4.235459..., (13.0.6)

arriving at the number 19149 + 2780 = 166033920 in (A.5.1).

We can now connect to our holonomy bounds to prove Theorem A. By Proposition 11.1.8 and Lemma 12.1.1, we have a set of m = 14 (holonomic) functions linearly independent over Q(y) that are in Q y with the denominator types (13.0.2), contingent upon the Q-linear dependency (13.0.1). Hence it suffices to prove that (any one of) our holonomy bounds yields m &lt; 14: this will refute (13.0.1).

For example: Proof via Theorem 7.0.1. Applying Theorem 7.0.1, we obtain the upper bound m ≤

- 13.9938..., as computed in (A.5.1). □


- Proof via Theorem 6.0.2. Apply Theorem 6.0.2 with l = 1,r0 = e−1/2,γ1 = 14 · 0.209 = 2.926; we pick this particular parameter based on the numerics in Example 7.6.8. In this case, we have

1

0

2t · gφ,γ∗ (t)dt = 11.316,... and thus the holonomy bound reads

m ≤

11.316... +

1

14 · 2.9262 · log 256 ·

- 1

- 2


5448339453535586608000000000 8658833407565631122430056127 −

27 80

+

191 49

= 13.730... &lt; 14.

□

- Proof via Theorem 7.1.6. With the choice of parameters as in Example 7.4.6 with r0 = e−1/2 and r1 = 1, we obtain the bound (see equation 7.4.7)


m ≤ 13.7206... &lt; 14. □ Of course we may also apply other holonomicity bounds in § 7. See Example 7.4.6

with four parameters ri rather than two, and Examples 7.5.9 and 7.6.8.

- Remark 13.0.7. Had we stayed in the cruder framework e = 0 of Theorem 2.5.1 without added integrals, we would have had to augment b to the array


 

 

t

0 2 2 2 2 2 2 2 2 2 2 2 2 2

b′ :=

- 0 0 0 2 2 2 2 2 2 2 2 2 2 2
- 0 0 1 0 0 0 0 0 0 1 1 1 1 1


### .

Note that although this b′ is not of the particular form in Theorem 6.0.2, we could apply the more general denominator formula (8.0.2) in Theorem 8.0.1. However, for the sake of simplicity, we give a good enough estimate of τ♭♭(b′) which is sufficient to illustrate the necessity of working with nonzero e. On one hand, the upper bound argument in Remark 8.0.6 applies to those b′ such that every column in b′ has two values including one of which is 0. Therefore we have τ♭♭(b′) ≤ (2 + 2 + 1) − 1412(12 · 2 + 32 · 2 + 82 · 1) = 327 = 4.571....

On the other hand, by the definition of (8.0.2), we have an easy lower bound by only considering n satisfying that nj

1 ≥ ij

and then we have τ♭♭(b′) is at least

### &gt; nj

implies ij

1

2

2

1 · 0 + 3 · 2 + 5 · (2 + 1) + (7 + 9 + . . . + 17) · (2 + 2) + (19 + 21 + 23 + 25 + 27) · (2 + 2 + 1) 142

884 196

= 4.510 . . . ,

=

a significantly worse value than (13.0.6). △ 14. Products of two logarithms

In this section, we apply our methods to certain products of logarithms. Baker’s theorem [Bak22] gives a definitive result for linear forms in logarithms, even over Q, but we still do not know how to show that log 2·log 3 or π·log 2 is irrational. While our methods cannot (as yet!) handle those cases either, we do prove Theorem C, which we recall again here:

- m

- n − 1 &lt;


1 106

Theorem 14.0.1. Let m,n ∈ Z ∖ {−1,0} be integers such that

. Then

1 m

1 n

log 1 +

(14.0.2) is irrational. Moreover, for m ̸= n, the following are linearly independent over Q:

log 1 +

1 n

1 m

1 n

1 m

, log 1 +

, log 1 +

log 1 +

. (14.0.3)

1, log 1 +

- Remark 14.0.4. We could certainly improve the constant 10−6 by our methods, but some computation suggests that it is unlikely one could do better than (say) 10−4, and most likely not even that far; we make this choice of constant for its relative simplicity. △


The degenerate case of m = n is a trivial consequence of the transcendence of log r for r &gt; 0 in Q ∖ {1}, and so we shall assume that m ̸= n. We begin by recalling a proof of the irrationality of

1 m

log 1 +

(14.0.5)

for m ≥ 1 from [AR79, AR80, Chu79, vdP79, vdP80]), based on the method of Ap´ery limits. It is closely related to the construction we recounted in Basic Remark 2.10.1, and also to the Hermite–Pade´ construction in § 3.3.7 for the logarithm function.

Let a &gt; 1 be an integer. The function A(a,x) :=

∞

1 √1 − 2ax + x2

un(a)xn (14.0.6)

=

n=0

lies in Z x if a is odd and in Z x/2 otherwise, and satisfies the first order ODE

- (1 − 2ax + x2)y′ + (x − a)y = 0. (14.0.7)

There is a unique solution to the non-homogenous ODE

- (1 − 2ax + x2)y′ + (x − a)y = 1


with coefficients in Q that is holomorphic and vanishes at 0; it is given by H(a,x) :=

x

dt √1 − 2at + t2

1 √1 − 2ax + x2

0

1 √1 − 2ax + x2

log a − x − 1 − 2ax + x2 − log(a − 1)

=

(14.0.8)

∞

ax2 2

(3a2 − 1)x3 6

vn(a)xn ∈ Q x ,

= x +

+

+ ... =

n=0

and moreover the coefficients vn(a) satisfy [1,2,...,n]vn(a) ∈ Z if a is odd and satisfy [1,2,...,n]2nvn(a) ∈ Z otherwise. By (14.0.8), we have the formula

x

a + 1 a − 1

1 √1 − 2ax + x2

dt √1 − 2at + t2

- 1

- 2


H(a,x) −

log

A(a,x) =

,

√a2−1

a−

√a2 − 1 due to multiplying (−1) monodromies of both factors after an analytic continuation along a simple loop enclosing that singularity. This is the same mechanism for overconvergence as in § 2.11.12, as well as in § 11.1 with the canceling automorphy weights in the Eisenstein series A and the Eichler integral B − 21L(2,χ−3). The case at hand is readily seen to be equivalent, upon notational changes, to the respective ODEs (3.3.12) and formulas (3.3.8) arising from the diagonal Hermite–Pad´e table for the logarithm function, which we recounted in § 3.3.7 and § 3.3.13.

whose right-hand side overconverges at the singularity x = a −

It follows that

vn(a) un(a) →

- 1

- 2


a + 1 a − 1

lim

log

(14.0.9)

n→∞

sufficiently quickly to prove the irrationality of this quantity for any odd a ≥ 3 or any even a ≥ 4 in light of the inequalities

√

5.828... = 3 + 2

2 &gt; e = 2.718..., 7.872... = 4 +

√

15 &gt; 2 · e = 5.43656... If we let a = 1 + 2m, then

a + 1 a − 1

1 m

log

= log 1 +

,

giving the irrationality of (14.0.5), as promised (with a pretty decent irrationality measure, improved further by Chudnovsky [Chu79, Chu83b] by a closer study of this argument).

Now let us consider the arithmetic of the quantities log

a + 1 a − 1

b + 1 b − 1

(14.0.10) for pairs of integers a ̸= b. From (14.0.9), it is obvious that

log

vn(b) un(b) →

1 4

vn(a) un(a) ·

a + 1 a − 1

b + 1 b − 1

log

log

. (14.0.11)

lim

n→∞

However, this certainly does not converge fast enough to prove irrationality of the right-hand side through any elementary analysis. We shall nevertheless see that as long as a/b is sufficiently close to 1, this quantity is approachable via our new methods based on the function-theoretic properties of the generating series themselves, and basic properties of the Hadamard product operation which allows to construct new G-functions with the desired Ap´ery limit.

For each pair of integers a,b ∈ Z ∖ {−1,0,1}, let us write ηa :=

a + 1 a − 1

1 2

b + 1 b − 1

- 1

- 2


log

, ηb :=

log

,

1 4

a + 1 a − 1

b + 1 b − 1

ηa,b := ηaηb :=

log

log

.

We shall assume that a ̸= ±b, as the irrationality and, indeed, the transcendence of ηa,a = −ηa,−a = ηa2 is already known. Our approach to the arithmetic properties of the product of the Ap´ery limits ηa,b = ηaηb is via the Hadamard product of the underlying G-functions.

## 14.1. Hadamard products and Ap´ery limits. Let ⋆ denote the Hadamard

product operation on power series: ( anxn) ⋆ ( bnxn) := anbnxn. The function

PA(x) := A(a,x) ⋆ A(b,x) = un(a)un(b)xn (14.1.1) satisfies the following ODE M(PA(x)) = 0:

(−1 + x)x(1 + x)(1 − 4abx − 2x2 + 4a2x2 + 4b2x2 − 4abx3 + x4)y′′

+ (−1 + 8abx + 5x2 − 12a2x2 − 12b2x2 + 16abx3 − 7x4 + 4a2x4 + 4b2x4 − 8abx5 + 3x6)y′

+ (ab − (−1 + 3a2 + 3b2)x + 8abx2 − (2 + a2 + b2)x3 − abx4 + x5)y = 0.

(14.1.2) The points x = 1 and x = −1 are only apparent singularities, as long as (a−b) ̸= 0 and (a + b) ̸= 0 respectively. This follows both by general properties [Had1899] of the Hadamard product but can also be verified directly by computing the indicial equation (which is R(R − 2) = 0), and then verifying that there are two linearly independent power series solutions. For example, for a putative solution cn(x + 1)n, the coefficients cn satisfy a recurrence of the form

(a + b)2n(n − 2)cn = 12(a + b)2cn−1 − 4(a + b)2(n − 2)cn−1(7n − 9)(n − 2)

+ 6(a + b)2cn−2 + (n − 2)cn−2(...) + ...,

which implies that there is at least one solution of the form x2 + ..., but there is another of the form:

(x + 1)3 4

(x + 1) 2 −

+ ... ∈ Q a,b,x + 1 ,

1 +

and the case of x = 1 is similar. The four roots of the quartic are exactly the products of the singularities of the order one ODEs, namely

(a ± a2 − 1) × (b ± b2 − 1).

Basic Remark 14.1.3. If a and b are large and a/b is very close to one, then the four nonzero finite singularities of (14.1.2) are grouped as follows:

- (1) One singularity α very close to 0.
- (2) Two singularities very close to 1.


- (3) One very large singularity (“close to ∞”).


In addition to these, 0 and ∞ themselves are also (essential) singularities. We shall construct (assuming a linear relationship over Q between the quantities (14.0.3)) a function H ∈ Q x with denominator type τ = [1,2,3,...,n]2, satisfying a nonhomogenous version of (14.1.2), and overconvergent beyond α. When considering functions on P1 ∖ {0,1,∞} with τ = [1,2,...,n]2, we are required by § 2.9.5 to choose an auxiliary function φ : D → C ∖ {1} with φ(0) = 0 and φ−1(0) = 0. If we restrict φ to the disc D(0,1 − ε) for any ϵ ∈ (0,1/2], then the image of φ will avoid a small open ball containing 1 and an open ball containing ∞, and satisfy #φ−1(α) = 1. This is the type of setting where our holonomy bounds can be applied, for we can include not only the (presumably non-existent!) functions H(x) and their derivatives, but also the pure functions on P1 ∖ {0,1,∞} the we devised in § 10. As a practical matter, our maps φ are of the form λ ◦ ψ or, in the equivalent P1 ∖ {0,4,∞} setting, h ◦ ψ for some map ψ : D → D, which we take as the Riemann map of a suitably chosen domain in D. But even though the function λ for example avoids 1 on D, to avoid the values within ε of 1 requires taking ψ to have significantly smaller conformal radius unless ε is extremely small. For example, if the image of ψ(D) inside D included the point 3/4, then φ = λ ◦ ψ on D would already include the value

λ(3/4) = 0.9999999999999798332...

This numerology is ultimately what forces the hypothesis that |m/n − 1| is very small. △

14.1.4. The overconvergent space. We now consider solutions to a non-homogenous version of the product ODE (14.1.2). Denoting the corresponding differential operator of (14.1.2) by M, then we also have the following identities:

M(H(a,x) ⋆ A(b,x)) = − b + 3ax − 3bx2 + ax3, M(A(a,x) ⋆ H(b,x)) = − a + 3bx − 3ax2 + bx3, M(H(a,x) ⋆ H(b,x)) = − 1 + 2x2 − x4.

We further claim that the functions:

- Pa := (H(a,x) − ηaA(a,x)) ⋆ A(b,x) = (vn(a) − ηaun(a))un(b)xn,
- Pb := A(a,x) ⋆ (H(b,x) − ηbA(b,x)) = un(a)(vn(b) − ηban(b))xn,


Pab := H(a,x) ⋆ H(b,x) − ηa,bA(a,x) ⋆ A(b,x)

(14.1.5)

= (vn(a)vn(b) − ηa,bun(a)un(b))xn

= ηaun(a)(vn(b) − ηbun(b)) + ηb (vn(a) − ηaun(a))un(b) xn

+ (vn(a) − ηaun(a))(vn(b) − ηbun(b))xn

√a2 − 1)(b −

√b2 − 1). This follows from the bounds

are overconvergent beyond the smallest cusp (a −

- |vn(a) − ηaun(a)| = O((a − a2 − 1)n(1−ϵ)),

- |vn(b) − ηbun(b)| = O((b − b2 − 1)n(1−ϵ)),


together with

|vn(a)|,|un(a)| = O((a + a2 − 1)n(1+ϵ)), |vn(b)|,|un(b)| = O((b + b2 − 1)n(1+ϵ)).

Another way to express the power series decomposition of Pab in the last two lines of (14.1.5) is as follows:

Pab = ηaA(a,x) ⋆ (H(b,x) − ηbA(b,x)) + ηb (H(a,x) − ηaA(a,x)) ∗ A(b,x)

+ (H(a,x) − ηaA(a,x)) ⋆ (H(b,x) − ηbA(b,x))

The general fact [Had1899] that we exploited here is the overconvergence of the Hadamard product of any set of holonomic power series, at least one among which is an overconvergent branch in the sense of § 2.9. This was essentially combined with the Jacobson identity 1 − xy = (1 − x) + (1 − y) − (1 − x)(1 − y), familiar for example from the proof of the nilpotence of the augmentation ideal of the Fp-group ring of a finite p-group.

- 14.1.6. Construction of the unlikely G-function. Assume now and until the end of


the proof of Theorem 14.0.1 that there exist integers r0, ra, rb, and rab not all zero such that

raηa + rbηb + rabηa,b = r0. (14.1.7) Then the linear combination

P := raPa + rbPb + rabPab

= raH(a,x) ⋆ A(b,x) + rbA(a,x) ⋆ H(b,x)

(14.1.8)

+ rabH(a,x) ⋆ H(b,x) + r0A(a,x) ⋆ A(b,x)

= cn(a,b)xn ∈ Q x

is also from the overconvergent space § 14.1.4, but now it has rational coefficients. This is the G-function, contingent upon our absurd hypothesis of a linear dependency (14.1.7), that will ultimately be rejected by our holonomy bounds. The analytic properties of this unlikely function follow from the overconvergence in § 14.1.4; we now collect the arithmetic properties. If both a and b are odd, then un(a),un(b) ∈ Z and moreover both [1,2,...,n]vn(a) and [1,2,...,n]vn(b) lie in Z. Therefore, in the Hadamard products construction,

[1,2,...,n]2cn(a,b) ∈ Z. Moreover, with a = 1 + 2m and b = 1 + 2n, the non-existence of a linear relationship (14.1.7) is exactly the thesis of Theorem C. (The conditions a,b ∈ Z∖{−1,0,1} become m,n ∈ Z ∖ {−1,0}.) Thus to prove Theorem C it suffices to assume the existence of a relationship (14.1.7) and a function P(x) as in (14.1.8), and establish a contradiction.

- Definition 14.1.9. With ra, rb, and rab satisfying (14.1.7), let P(x) be defined as in equation (14.1.8), and let


x

x − 1 ∈ Q y . With PA(x) = A(a,x) ⋆ A(b,x) as in (14.1.1), let

G(y) := P(x) + P

GA(y) := PA(x) + PA

x x − 1

,

hence GA(y) ∈ Z y if a,b are odd, and GA(y) ∈ Z[1/2] y otherwise. △

As in the proof of Theorem A, we will work with the Y0(2) picture in the dictionary of § 9, and refute the existence of a G-function G ∈ Q y (contingent upon the existence of a relation (14.1.7)), of the denominators type [1,...,2n]2 and “close to” the P1 ∖{0,4,∞} type that we studied in § 10. We record the following properties of G in Proposition 14.1.11 below, after the following definitions:

x x − 1

- Definition 14.1.10. Let ya±,b± denote the y := π(x) = x +


x = a ± a2 − 1 b ± b2 − 1 ,

images of

where all four pairs of signs are being considered. Let L denote the pushforward of M under π, so that L(GA(y)) = 0. △

Recall that our present discussion is conditional on supposing a Z-linear relation (14.1.7). At this point, we make the additional assumption that the integers a,b ∈ Z ∖ {±1} are odd.

Proposition 14.1.11. With a,b ∈ Z ∖ {±1} odd, the functions G(y) ∈ Q y

and GA(y) ∈ Q y of § 14.1.9 have denominator types [1,...,2n]2 and 1, respectively. Moreover, L(GA(y)) = 0 and L(G(y)) ∈ Q[y] for some non-zero linear differential operator L over Q(y) satisfying:

- (1) L has no singularities besides y ∈ 0,4,ya±,b±,∞ .
- (2) L has Z/2 local monodromy around the singularity y = 4.


We shall write down L explicitly in § 14.2 below; the exact form of the polynomial L(G(y)) ∈ Q[a,b,y] can be computed but will not be important.

- 14.2. The differential equation L(GA) = 0. Before giving the statement and proof of Lemma 14.3.1 (the analog of of Lemma 12.1.1), we shall examine the


ODE L(GA) = 0 in more detail. Because of the length of this computation, it makes more sense to present it separately rather than interweave it with the proof of Lemma 14.3.1, compared to the corresponding facts concerning the Zagier functions which are proved during the proof of Lemma 12.1.1. However, the reader may well want to look ahead to the statement of Lemma 14.3.1 to see where we are going. One can compute from (14.1.2) the following explicit form of L:

4

ci(y)G(Ai)(y) = 0,

L(GA) =

i=0

where ci(y) are certain polynomials with c0(y) = R12(y) c1(y) = R16,A(y) c2(y) = yR16,B(y) c3(y) = y2(y − 4)R15(y) c4(y) = (y − 4)2y3R4(y)R10(y).

(14.2.1)

Here Rd(y) denotes an irreducible polynomial of degree d (with respect to y) in Q(a,b,y), and the subscripts A and B denote that R16,A and R16,B are distinct. The polynomial

x x − 1

(1 − x)4R4 x +

√b2 − 1) as 4 of its 8 roots, together with the images of these roots under the involution w(x) = x/(x − 1). In particular, the roots of R4(y) are the singularities ya±,b± of L. The polynomial R4(y) is given explicitly by

√a2 − 1)(b±

has (a±

R4(y) = 1 + 4y − 8a2y − 4aby − 8b2y + 16a2b2y + 4y2 − 12a2y2 + 16a4y2

+ 20aby2 − 16a3by2 − 12b2y2 − 16ab3y2 + 16b4y2 − 8a2y3 + 16aby3 − 16a3by3 − 8b2y3 + 32a2b2y3 − 16ab3y3 + 4a2y4 − 8aby4 + 4b2y4,

Unlike with R4(y) or the other accompanying powers of y and (y − 4) appearing in c4(y) of (14.2.1), the roots of R10(y) are not genuine singularities of L. More precisely, this is true if the roots of R10(y) are distinct from those of R4(y)y(y −4), and this will hold under our assumptions by Lemma 14.2.6 and Lemma 14.2.4

### proved below. The polynomial R10(y) is given explicitly by

4a2b2 + 9y − 27a2y − 102aby + 144a3by − 27b2y + 207a2b2y − 128a4b2y

+ 144ab3y − 160a3b3y − 128a2b4y + 64y2 − 93a2y2 + 228a4y2 − 284aby2 + 740a3by2 − 992a5by2 − 93b2y2 − 818a2b2y2 − 16a4b2y2 + 740ab3y2 + 1208a3b3y2 + 228b4y2 − 16a2b4y2

+ 64a4b4y2 − 992ab5y2 + 164y3 − 132a2y3 − 804a4y3 + 432a6y3 − 100aby3 + 1218a3by3

+ 2360a5by3 − 1536a7by3 − 132b2y3 − 1108a2b2y3 − 856a4b2y3 + 1856a6b2y3 + 1218ab3y3 − 3120a3b3y3 − 448a5b3y3 − 804b4y3 − 856a2b4y3 − 16a4b4y3 + 2360ab5y3 − 448a3b5y3 + 432b6y3

+ 1856a2b6y3 − 1536ab7y3 + 168y4 − 18a2y4 − 1476a4y4 + 432a6y4 − 108aby4 − 840a3by4

+ 688a5by4 + 384a7by4 − 18b2y4 + 4384a2b2y4 − 8864a4b2y4 + 4384a6b2y4 − 840ab3y4

+ 15744a3b3y4 − 11744a5b3y4 − 1476b4y4 − 8864a2b4y4 + 13920a4b4y4 + 688ab5y4 − 11744a3b5y4

+ 432b6y4 + 4384a2b6y4 + 384ab7y4 + 32y5 + 180a2y5 + 2467a4y5 + 792a6y5 − 720a8y5 − 424aby5 − 4228a3by5 + 440a5by5 + 1824a7by5 + 180b2y5 + 3554a2b2y5 − 15928a4b2y5 + 5104a6b2y5 − 4228ab3y5 + 29392a3b3y5 − 25088a5b3y5 + 2467b4y5 − 15928a2b4y5 + 37760a4b4y5 + 440ab5y5 − 25088a3b5y5 + 792b6y5 + 5104a2b6y5 + 1824ab7y5 − 720b8y5 − 32y6 − 336a2y6 + 258a4y6 − 3840a6y6 + 480a8y6 + 736aby6 + 1064a3by6

+ 6680a5by6 − 4320a7by6 − 336b2y6 − 2676a2b2y6 + 6976a4b2y6 + 10688a6b2y6 + 1064ab3y6 − 19632a3b3y6 − 12256a5b3y6 + 258b4y6 + 6976a2b4y6 + 10816a4b4y6 + 6680ab5y6 − 12256a3b5y6 − 3840b6y6 + 10688a2b6y6 − 4320ab7y6 + 480b8y6 − 576a2y7 − 1392a4y7 + 4368a6y7 + 1152aby7

+ 5312a3by7 − 12848a5by7 + 576a7by7 − 576b2y7 − 7840a2b2y7 + 12912a4b2y7 − 1104a6b2y7

+ 5312ab3y7 − 8864a3b3y7 − 768a5b3y7 − 1392b4y7 + 12912a2b4y7 + 2592a4b4y7 − 12848ab5y7 − 768a3b5y7 + 4368b6y7 − 1104a2b6y7 + 576ab7y7 + 192a2y8 + 168a4y8 − 960a6y8 − 384aby8 − 864a3by8 + 1568a5by8 + 192b2y8 + 1392a2b2y8 + 2368a4b2y8 − 288a6b2y8 − 864ab3y8 − 5952a3b3y8 + 1152a5b3y8 + 168b4y8 + 2368a2b4y8 − 1728a4b4y8 + 1568ab5y8

+ 1152a3b5y8 − 960b6y8 − 288a2b6y8 + 160a4y9 − 640a3by9 + 448a5by9 + 960a2b2y9 − 1792a4b2y9 − 640ab3y9 + 2688a3b3y9 + 160b4y9 − 1792a2b4y9 + 448ab5y9 − 32a4y10

+ 128a3by10 − 192a2b2y10 + 128ab3y10 − 32b4y10.

We also find that

(y − 4)3y5R4(y)3 R10(y)

c3(y) c4(y)

d dy

=

log

.

We compute that the discriminant of R10(y) has the form (up to an element of Q×): ∆y(R10(y)) = (a − b)12(a + b)6(1 + 4a2 − 4ab)(1 + 4b2 − 2ab) × (−3 + 4a2 − 4ab + 4b2)Φ14(a,b)Φ79(a,b),

(14.2.2)

where Φd(a,b) ∈ Q(a,b) is irreducible, satisfies Φd(a,b) = Φd(b,a), and is of degree d when considered as a univariate polynomial in either a or b. We also compute the resultant Resy(R4(y),R10(y)) to be, up to a non-zero rational scalar; equal to

(a − b)8(a + b)6(1 + 4a2 − 4ab)(1 + 4b2 − 2ab) × (−3 + 4a2 − 4ab + 4b2)2(9 + 16a2 − 40ab + 16b2)Φ26(a,b).

(14.2.3)

It is easy to verify (reduce modulo 2) that none of the quadratic factors vanish for integer a,b ∈ Z and any of the Φ above. One strongly suspects that there are no other integral solutions to Φd(a,b) = 0 for the other d except for certain degenerate solutions for some of these polynomials when a = b or a = −b. The general Siegel theorem [Zan14, § II.I], see also [BG06, Thm. 7.3.9], certainly guarantees that every irreducible nonrational affine algebraic curve has at most a finite number of integral points; and here, as each of the polynomials Φ14,Φ26, and Φ79 turns out to have its highest degree homogeneous piece divisible by ab(a − b) (the degrees of these polynomials are, respectively, 18,34, and 92), and hence is not proportional to a power of an irreducible polynomial over Q, Runge’s method [BG06, § 9.6.5] (see also [Mas16, § 4] for a gentle and practical introduction) provides in principle an exhaustive algorithm to enumerate all the integer solutions of these equations. For

- our purposes here, since we are studying the pairs (a,b) with |a| ≍ |b|, we shall exploit this hypothesis in the sequel as it spares us the routine but grueling task of carrying out these computations.


Lemma 14.2.4. Assume that a,b ∈ Z ∖ {1,0,−1} with a ̸= ±b satisfy one of the following inequalities:

1 2

a b

1 2

- a

- b − 1 &lt;


. Then:

,

+ 1 &lt;

- (1) R4(y) is irreducible.
- (2) R10(y) is co-prime to R4(y). In particular, the resultant (14.2.3) is nonvanishing.


√a2 − 1)(b −

√b2 − 1) as a root.

x x − 1

include (a −

Proof. The roots of R4 x +

Hence, if we show that Q(√a2 − 1) and Q(√b2 − 1) are distinct non-trivial real quadratic fields, then R4(y) is absolutely irreducible since it has at least one root of degree 4. The assumptions on a and b certainly imply that a2−1 and b2−1 are not squares, so Q(√a2 − 1) and Q(√b2 − 1) are quadratic fields. If they define the same field, then there exist integers D,X,Y ∈ Z with D squarefree such that (a2 − 1) = X2D and (b2 − 1) = Y 2D, and so (a,X) and (b,Y ) are solutions to the Pell equation u2 − Dv2 = 1. Let us consider the case when a &gt; b &gt; 0, the proof applies in the other cases mutatis mutandis. After checking the small cases explicitly, we may assume that b ≥ 8 (note that bounding b also bounds a). We deduce that, for positive algebraic integer unit ε &gt; 1 in Q(

√

D), there is an equality (a + X

√

√

D) = ε(b + Y

D).

The left hand side lies in the interval [2a − 1,2a]. The right hand side lies in the interval ε[2b − 1,2b]. Hence

a/b 1 − 21b

16 10

- 2a

- 2b − 1


3/2 1 − 1/16

≤

=

=

. (14.2.5)

1 &lt; ε &lt;

On the other hand, any unit ε &gt; 1 of a real quadratic field satisfies ε ≥

√5 + 1 2

16 10

&gt;

,

contradicting equation (14.2.5). The first claim follows. Now if R10(y) has a common factor with R4(y), it must be divisible by R4(y). However, we may now

synthetically divide one polynomial by the other and the four coefficients of the remaining polynomial of degree ≤ 3 must all be zero. But there are no such solutions in a and b to these four equations — already taking the resultant of any two of them gives an explicit polynomial in a with no integers roots in Z ∖ {−1,0,1}. □

We also have the following slightly unpleasant calculus exercise:

- Lemma 14.2.6. Assume that a,b ∈ Z ∖ {1,0,−1} satisfy:


- a

- b − 1 &lt;


1 103

.

0 &lt;

Then R10(y) is separable. Moreover, Resy(R10(y),y(4 − y)) which equals

48a2b2(9 + 16a2 − 40ab + 16b2)(−45 + 80a2 − 128ab + 80b2)Φ4(a,b) is non-vanishing.

Proof. Let ε = 1/1000. First let us consider ∆y(R10(y)) as a polynomial where the coefficient a varies while b ∈ Z is fixed. From (14.2.2), the only factors which could possibly vanish for a ∈ Z are Φ14(a,b) and Φ79(a,b). We examine each of these cases in turn. Consider the case of Φ14(a,b), and with a and b of the same sign. Let b = a(1 + x), so |x| ≤ ε. Then

Φ14(a,a(1 + x)) Φ14(a,a)x2a4

= Q4(x) + a−2Q2(x) + a−2Q0(x)(ax)−2

(14.2.7)

12

Ψ−1,12(a) a3(ax)Φ14(a,a)

Ψi,12(a) a4Φ14(a,a))

xi

+

+

,

i=0

where Ψi,12 for i = −1,...,12 are explicit polynomials in a of degree at most 12, and Qi(x) is an explicit polynomial in x with Qi(0) ̸= 0. Moreover, Q4(0) = 2 and is bounded below on the interval x ∈ [−1/1000,1/1000] by something only very slightly less than 2. Now we exploit the fact that b ∈ Z is an integer to deduce that ax ∈ Z, and so |ax| ≥ 1. But assuming |ax| ≥ 1 and |x| ≤ 1/1000, all the other terms in (14.2.7) are clearly of order O(a−2) with explicitly computable constants, and so with the na¨ıve triangle inequality bound, the left-hand side does not vanish as soon as a is large enough. To be completely explicit, we find that, for |a| ≥ 1000,

|Q4(x)| ≥ 1.984, |Q0(x)|,|Q2(x)| ≤ 10−5,

Ψ−1,12(a)

- a3Φ14(a,a) ≤ 10−10, Ψi,12(a)

- a4Φ14(a,a) ≤ 10−10, i = 0,...,12


from which the non-vanishing of Φ14(a,b) comfortably follows from equation (14.2.7). For |a| &lt; 1000, note that there are no integers b satisfying the assumed inequalities on a and b. Alternatively, for any integer |a| ≤ 1000, one can check that Φ(a,b) = 0 has no integer roots except for (a,b) = (1,1) and (−1,−1). The argument

for Φ79(a,b) is entirely similar. The analogue of (14.2.7) in this case is

Φ79(a,a(1 + x)) a24x12Φ79(a,a)

= Q24(x)

5

a−2−2iQ22−4i(x)(ax)−2i + a−2−2iQ20−4i(x)(ax)−2i−2

+

i=0

67

11

Ψi,68(a) a24Φ79(a,a)

Ψ−i,68(a) a24−iΦ79(a,a)(ax)i

xi

+

+

i=0

i=1

(14.2.8) Where Ψi,68(a) has degree at most 68, and Φ79(a,a) has degree 70. Precisely the same argument as above holds (for |a| ≥ 1000), again with a (very) comfortable margin, namely,

|Q24(x)| ≥ 173210,

a−2|Qk(x)| ≤ 30, 1 ≤ k ≤ 12, aΨ−i,68(a)

a24−iΦ79(a,a) ≤ 10−20, i = 1,...,11 Ψi,68(a) a24Φ14(a,a) ≤ 10−20, i = 0,...,67.

□

- 14.3. Linear Independence of pure functions and functions arising from G. Now, in a manner similar to § 12.1 (and with corresponding notation!), we have the following analogue of Lemma 12.1.1. (Remark 12.1.2 concerning Lemma 12.1.1 is equally relevant in this case.)


- Lemma 14.3.1 (17 functions, logarithmic version). Assume that a and b satisfy the assumptions of Lemma 14.2.6. Then the ten functions


G(y) − G(0) − G′(0)y y2

G(y) − G(0) y

yG(y)dy, G(y)dy,

dy,

dy,

2

3

2

G(y) − G(0) − G′(0)y − G′′(0)y

2 − G′′′(0)y

G(y) − G(0) − G′(0)y − G′′(0)y

2 y3

6 y4

dy, G(y),G′(y),G′′(y),G′′′(y),

dy,

together with the seven functions Bi(y) for i = 1,...,7, are linearly independent over C(y).

Proof. We proceed exactly as in the proof of Lemma 12.1.1. Namely, using a monodromy argument we replace G(y) by G(y) and then with ∆ = G(y) − G(y) we reduce to having to show that a certain combination of derivatives and integrals of ∆ only are linearly independent. However, ∆ will now be a homogenous solution to the ODE L = 0, and so it suffices to consider the case ∆(y) = GA(y). As in the proof of Lemma 12.1.1, we are reduced to an equation of the form

1

3

bi(y)GA(i)(y). (14.3.2)

ai GA(y)yi dy =

i=−4

i=0

which we analyze by considering the local expansions at the singular points of L described in Proposition 14.1.11.

Here the roots of R4(y) are genuine singularities of the ODE, whereas the roots of R10(y) are not. Now, writing

∞

ri(y − α)i,

b3(y) =

i=N

with N = Nα and ri = ri,α, just as in the proof of Lemma 12.1.1, we have: b′3(y) + b2(y) −

c3(y) c4(y)

b3(y) = 0,

c2(y) c4(y)

b′2(y) + b1(y) −

b3(y) = 0,

(14.3.3)

c1(y) c4(y)

b′1(y) + b0(y) −

b3(y) = 0,

1

c0(y) c4(y)

b′0(y) −

aiyi,

b3(y) =

i=−4

and inductively solving for bi(y) the last equality in equation (14.3.3) around vari-

- ous α is as follows:


- (1) If α = 0, the last equality becomes: 1

i=−4

aiyi = −1 4

(3 − N)2(5 − 2N)2rNyN−4 + ...

- (2) If α = 4, it becomes: 1

i=−4

aiyi = −1 4

(3 − N)(2 − N)(5 − 2N)(3 − 2N)rN(y − 4)N−4 + ...

- (3) If α is a root β of R4(y), the last equality becomes: 1

i=−4

aiyi = −(3 − N)2(2 − N)(1 − N)rN(zy − α)N−4 + ...

- (4) If α is a root γ of R10(y), 1

i=−4

aiyi = (3 − N)(2 − N)(1 − N)(1 + N)rN(y − α)N−4 + ...

- (5) At α → ∞, with b3(y) = yN


∞

riy−i, we have

i=N

1

aiyi = −(5 − N)(4 − N)2(3 − N)rNzN−4rNyN−4 + ...

i=−4

From these we deduce that:

N0 ≥ 0 N4 ≥ 2 Nβ ≥ 1 Nγ ≥ − 1

(14.3.4)

N∞ ≤ 5.

This allows us to write:

(y − 4)2R4(y) R10(y)

b3(y) =

Q(y), (14.3.5) Hence we may write

Q(y) = q0 + q1y + q2y2 + ...q9y9. We find that, as a ratio of polynomials in y, we have

1

S42(y) y4R104 (y)

aiyi =

(14.3.6)

i=−4

for a polynomial S42(y) ∈ Q(a,b,y) of degree 42. Note for degree reasons, this already implies that a1 = a0 = a−1 = 0), Now solving for q0,...,q9 in order to account for a single factor of R10(y), we obtain a system of 10 linear equations in 10 unknowns. If we take the corresponding determinant of the matrix, we obtain a (symmetric) polynomial in a and b of the form:

(a − b)98a4b4(a + b)12(1 + 4a2 − 4ab)2(1 + 4b2 − 4ab)(−3 + 4a2 − 4ab + 4b2)2 (9 + 16a2 − 40ab + 16b2)2(−45 + 80a2 − 128ab + 80b2)2 Φ4(a,b)Φ6(a,b)Φ14(a,b)Φ26(a,b)Φ79(a,b).

But each of these irreducibles factor is also a factor of

∆yR10(y)Resy(R10(y)R4(y))Resy(R10(y),y(y − 4)), which under our assumptions do not vanish by Lemmas 14.2.4 and 14.2.6 respectively. Hence the determinant is non-zero, which means that the qi = 0, but then all the ai are zero, and there are no linear relationships, as claimed. □

- 14.4. Location of the singularities. As noted in Proposition 14.1.11, the singu-


larities of L in the Y0(2) domain away from 0,4,∞ are located at the points ya±,b± of Definition 14.1.10, given by the y := x2/(x − 1) = x + x/(x − 1) images of

x = a ± a2 − 1 b ± b2 − 1 .

Let us assume that ε &lt; 10−6, and that m n − 1 &lt; ε.

If m and n are distinct integers, then 1 ≤ |m − n| &lt; |n|ε, so |m|,|n| ≥ ε−1. Let a = 2m + 1 and b = 2n + 1. An elementary computation shows that, if η = (a + √a2 − 1)(b −

√b2 − 1), that

η η − 1

1 ε

. On the other hand, if ξ = (a −

η +

&gt;

√b2 − 1), and if a ≥ b, then ξ &lt; ε2/4, and

√a2 − 1)(b −

ε4 16

ξ ξ − 1 ≤

. Moreover, ξ−1 &gt; 4/ε2, and

ξ +

ξ−1 ξ−1 − 1

16 ε2

1 ε

ξ−1 +

&gt;

&gt;

.

It follows that the singularities of L are all contained either within the disc

D(0,ε4/16) = D(0,10−122−4), or outside the disc

D(0,ε−1) = D(0,106).

- 14.5. The proof of Theorem C. The overall argument is entirely similar to § 13. A putative Z-linear dependency (14.1.7) with odd integers a,b ∈ Z ∖ {±1} reduces to the general Z-linear dependency


1 m

2ra log 1 +

1 m

+ 2rb log 1 +

1 m

+ rab log 1 +

1 n

log 1 +

= 4r0,

writing a = 2m + 1,b = 2n + 1. We want to prove that there is no such relation if 0 &lt; |1−m/n| &lt; 10−6, and we argue for the contradiction. By Proposition 14.1.11, the supposed relation produces a G-function with unlikely analytic and arithmetic properties, including denominator type [1,...,2n]2, which Lemma 14.3.1 promotes to some further associated functions, giving with § 10 a totality of 17 functions of type n[1,...,2n]2 and linearly independent over Q(y). We are now in a position to reject by this G-function an application of either one among Theorems 6.0.2, 7.0.1, or 7.1.13.

All these theorems are to be used after changing the letter x of their respective statements to the symmetrization letter y := x2/(x − 1), and with the following ordered list {fi}17i=1 of 17 functions in Lemma 14.3.1:

B1(y), B2(y), B3(y); B4(y), B5(y), G(y), G′(y), G′′(y), G′′′(y); B6(y), B7(y), yG(y)dy, G(y)dy,

G(y) − G(0) y

dy,

2

G(y) − G(0) − G′(0)y − G′′(0)y

G(y) − G(0) − G′(0)y y2

2 y3

dy, G(y) − G(0) − G′(0)y − G′′(0)y

dy,

2

3

2 − G′′′(0)y

6 y4

dy.

See (10.1.2), (10.1.4), and (10.2.1) for the functions B1,...,B7, and Definition 14.1.9 for the function G (which in the end will not exist). The principal denominator types for this ordered list of functions forms the 17 × 2 array

t

0 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 0 0 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2

b :=

,

and the added integrations vector is

e := (0,0,1;0,0,0,0,0,0;1,1,1,1,1,1,1,1).

For the ambient analytic map φ ∈ O(D) we now select φ := h ◦ ψ, where — yet again — h is the Y0(2) hauptmodul written in the τ = i∞ cusp-filling coordinate q = e2πiτ on the disc by the power series formula (9.0.1), and ψ : D → D is the holomorphic mapping from § A.6. Corollary 9.0.19 now applies with

- Proposition 14.1.11, taking Σ0Y


0(2) := {ya−,b−} to be the y := x+w(x) = x2/(x−1)

Figure 14.5.1. The ξ ∈ [1.5,2] fragment of the graph of (2/172)(9ξ + Iξ17(ξ)), displaying the interval ξ ∈ [1.7,1.78] being contained in the range of minimizer.

image of

Σ0Y (2) := (a − a2 − 1)(b − b2 − 1)

1 (2n + 1 + 2√n2 + n)(2m + 1 + 2√m2 + m)

=

;

and Σ1Y

0(2) := φ = h ◦ ψ. Thus the analyticity conditions for our holonomy bounds are satisfied.

0(2) := ∅, UY

0(2) := D(0,1/100), and of course, φY

For the denominator rates, the previous calculation now modifies to

1 · 0 + (3 + 5) · 2 + (7 + 9 + 11 + 13 + ... + 33) · 4 172

τ♭(b) =

=

1136 289

, (14.5.2)

and, from Figure 14.5.1 which reveals ξ ∈ [1.7,1.78] to be contained by the minimizing interval,

m

2 m2

τ♯(e) =

ei Iξm(ξ)

min

ξ

ei + max

1≤i≤m

ξ∈[0,m]

i=1

(2/172) 9ξ + Iξ17(ξ)

= min

ξ∈[0,17]

78419 242760

= (2/172) 9 · 7/4 + I717/4(7/4) =

.

Hence this time we obtain τ(b;e) = τ♭(b) + τ♯(e)

1136 289

78419 242760

=

+

1032659 242760

=

= 4.2538...,

(14.5.3)

(14.5.4)

arriving at the number 1032659242760 in (A.6.2).

We can once again conclude the proof by deriving a contradiction of the form m &lt; 17. Just as in the proof of Theorem A, this can be done in a number of ways. For example: applying Theorem 7.0.1, we obtain the upper bound m ≤ 16.2 as computed in (A.6.2). □

15. Complements and further questions

We close our paper with a discussion on some further open problems naturally posed by our method. But first, we discuss more closely the relationship between some of our results and more established methods.

15.1. Comparison to the Siegel–Bombieri–Chudnovsky theory. Theorem C is an irrationality result in two parameters (subject to certain archimedean constraints). In this section, we compare Theorem C to results previously available through the general arithmetic theory of special values of G-functions. We begin by recalling Siegel’s definition of a G-function, fixing for this purpose a field embedding Q → C:

Definition 15.1.1 (G-function). A power series f(x) = ∞n=0 anxn ∈ Q x is a G-function if it satisfies the following two properties:

- (1) f(x) is holonomic: it satisfies an ODE with coefficients in Q[x].
- (2) Both an and the denominators of the an have moderate growth, namely, the common denominator of a0,...,an grows at most exponentially in n, and the largest Galois conjugate an of an ∈ Q → C grows as most exponentially in n.


From condition (1), it follows that f(x) ∈ K x for some number field K/Q.

- As recalled in § 2.2, one expects ([FR17]) that for such an f(x), there should exist A ∈ N&gt;0, b ∈ Q&gt;0, and σ ∈ N such that


anAn+1[1,...,bn]σ ∈ OK ∀n ∈ N, (15.1.2) and moreover this is known unconditionally under the (conjecturally unnecessary) additional assumption that f(x) arises from geometry [And89, § V app.]. In any case, all the holonomic functions in our paper do have denominators subsumed by (15.1.2); they are manifestly G-functions.

The basic paradigm of the arithmetic theory of G-functions is captured by the following theorem:

Theorem 15.1.3. For any Q(x)-linearly independent set f1,...,fh ∈ Q x of G-functions with rational coefficients, there is a constant N0 = N0(f), effectively computable from the minimal ODEs of all the fi, such that the set

{n ∈ Z : the fi(1/n) are Q-linearly dependent or contain a divergent value} ⊂ [−N0,N0].

(15.1.4)

This result was envisioned in Siegel’s 1929 paper [Zan14, § VII] and proved, in the degree of abstraction that we state here, by David and Gregory Chudnovsky [CC85a], after the groundbreaking works of Galocˇkin [Gal74] (who had to assume the ‘factorials canceling property’ that reflects in the global nilpotence of the integrable connection; a difficulty already noted by Siegel himself), and Bombieri [Bom81] (who proved a general adelic theorem under the similar and ultimately equivalent condition — but by far easier to check than Galocˇkin’s — that the linear differential system is ‘Fuchsian of arithmetic type’.) The Chudnovskys’ main result [CC85a, Theorem III], [DGS94, Theorem VIII.1.5], [And89, § VI], [DV01] was precisely the proof of the global nilpotence property for all irreducible ODEs that possess at least one G-series formal solution.

Remark 15.1.5. In line with the discussion in § 3.3.3, the quantitative results on Siegel’s program are, of course, stronger and more general than this quintessential form extracted from the works of Galoˇckin, Bombieri, and the Chudnovskys. See Bombieri’s Main Theorem39 in [Bom81, page 49], and [CC85a, Theorems I and II], [D`eb86, § 1.2 Th´eor`eme Principal], [And89, § VII] for other treatments with closely related results. A great picture of the pre-1997 state of the subject is in [PS98, ch. 5 § 7]. For a more recent survey we refer to [Riv19, § 5.6], as well as to [FR18] for further developments. Many of the standard relaxations, such as the admission of the apparently more general special arguments x = a/n ∈ Q with |a/n| &lt; c1 exp −c2√log n · log log n , can be subsumed into the form (15.1.4) upon making explicit the dependence of N0 on the differential operator following [Bom81]. But (15.1.4) is also a form that directly connects to integral points on affine algebraic curves, and also to our framework in particular cases § 15.2. We comment on the former connection in our next paragraph.

While Bombieri’s general inequality is given in an adelic form over an arbitrary number field, the condition in Theorem 15.1.3 on rational coefficients is of a fundamentally arithmetic nature, and it is crucial for the effectivity clause on N0. If for instance in the {f1,...,fh} := {1,f} case one wants to handle algebraic number coefficients f ∈ Q x like in Remark 8.2.42, the Siegel–Shidlovsky-style proof logic in [CC85a, § 7] based on symmetric powers mandates that the hypothesis f(x) ∈/ Q(x) (non-rational functions) would need to be strengthened to f(x) ∈/ Q(x) (transcendental functions). And indeed, Siegel’s finiteness theorem on the integral points of non-rational affine algebraic curves has, to this day, not been resolved with an effective upper bound on the heights of the solutions40, but it can be shown to be equivalent to the f(x) ∈ Q(x), {f1,...,fh} = {1,f} case of the statement (15.1.4) with the assumption f ∈ Q x (of rational coefficients) relaxed to f ∈ Q x (coefficients from a number field). Hence, a statement such

- as (15.1.4) is a wide open question for the case of algebraic power series with coefficients from a number field other than Q or an imaginary quadratic field. The rational coefficients case handled by Theorem 15.1.3 reduces, in the algebraic case of f(x) ∈ Q(x)∩Q x , to Bombieri’s extension [BG06, Theorem 9.6.6], [Bom83, § IV], [D`eb85] of the classical Runge theorem: an effective resolution in (x,y) ∈ Z × Q of an irreducible bivariate Diophantine equation F(x,y) = 0 over Q when the highestorder homogeneous part of F(x,y) is not proportional to a power of an irreducible polynomial over Q. (More intrinsically, under the Runge splitting condition: the “divisor at infinity” used to give meaning to the integral points problem does not consist of a single Galois orbit of algebraic points on the algebraic curve. As is apparent from the explicit form of Bombieri’s inequality [Bom81, page 49], the condition is arithmetic in nature and cannot be attained by extending to a number field; see [BG06, Equation (9.26)] for the general form of Runge’s condition over the ring OK,S of S-integers of a number field K.) △


- 39Noting Andre´’s remark [And89, page 79] that a scalar coefficient ’2’ should be added in front of the summation over ζ ∈ sing0(L) in the term c24 in Bombieri’s Main Theorem.
- 40This is exactly the content of Hilbert’s Tenth problem for the case of Diophantine equations in two variables.


In these optics, our Theorem C may be considered as an (x,y) = (1/n,1/m) special values analog for the particular bivariate G-function

F(x,y) := log(1 − x)log(1 − y). (15.1.6)

- At least some basic results [Gal74, Gal75, Gal96, Hat98, Lys18] of this type are, of course, contained by the single variable Theorem 15.1.3, for instance one can evaluate the univariate G-function f(x) = log(1−x)log(1+x) at the point x = 1/n.


Already on an example as simple as this, the threshold term N0 arising from the general theory is extremely big; it is estimated in [Hat98] to be on the order of e170 in this example. As far as we are aware, the record-lowest threshold on which the irrationality log(1 − 1/n)log(1 + 1/n) ∈/ Q has been proved is Lysov’s n ≥ 33 in [Lys18], by explicit (special!) Hermite–Pad´e constructions. In this section, we investigate the scope of the general G-function methods on our Theorem C.

- 15.1.7. The scope of the single variable theory. To apply the single variable theory, we should treat k := m − n as a parameter, and consider the G-function


x

1 + kx ∈ Q x ; k := m − n ∈ Z, (15.1.8) whose value at x = 1/n gives the desired product of two logarithms:

f(x) := log(1 − x)log 1 −

f(1/n) = log(1 − 1/n)log(1 − 1/m) = F(1/n,1/m).

For notational simplicity alone, we shall only be concerned here with the irrationality of the product log(1 − 1/n)log(1 − 1/m), and not with its linear independence from the individual factors; this, of course, suffices for demonstrating the limitations of the general arithmetic theory of special values of G-functions. Thus we apply Theorem 15.1.3 with {f1,...,fh} := {1,f}. Then we need to quantify the N0 = N0(k) = N0(m − n) in Theorem 15.1.3 as a function of k, that is essentially of the height of the linear ODE.

We claim that log N0(k) ≍ log |k| for the minimal ODE of the function fk, by any of methods from the references that we listed in Remark 15.1.5 on the general arithmetic G-function theory.41 Given this claim, the condition that guarantees f(1/n) ∈/ Q from (15.1.4) becomes |n| &gt; |k|c for some absolute constant c ∈ R&gt;0, that is the condition

|1 − m/n| &lt; |k/n| &lt; |n|1−1/c.

This means that the cases of Theorem C that were implicitly known through the general G-functions theory are all under a condition of the form

0 &lt; |1 − m/n| ≪ |n|−κ, for some κ ∈ (0,1),

a condition necessary and sufficient for these general methods to apply; but a condition significantly stronger than our 0 &lt; |1 − m/n| &lt; 10−6.

41We omit the details, but the enterprising reader can find them in the latex source code for this paper available on the arXiv.

15.1.9. Multivariable G-function theory. The arithmetic theory of multivariable Gfunctions is still in its infancy; we refer to [AB97] for the geometric foundations, and to [Nag97] (for dimension two) and [DV01] (for arbitrary dimension) for the generalizations of the Chudnovskys’ fundamental theorem. It seems likely that a two-dimensional version of Siegel’s approximating forms scheme § 3.3.1, as carried

- out by Bombieri in [Bom81], might combine with standard nonvanishing methods [Dys47, Bom82] for Diophantine auxiliary constructions at a special point, to give the irrationality f(1/n,1/m) ∈/ Q of the specializations of a bivariate Gfunction f(x,y) ∈ Q x,y ∖ Q(x,y) at arguments of the form x = 1/n,y = 1/m,


where n,m ∈ Z ∖ {0} with log |n| ≫f 1 and log |m|/log |n| ≫f 1; to our knowledge, this kind of program has not as yet been worked out in the literature. The range |1−m/n| &lt; 10−6 that we obtained for (15.1.6) from the Ape´ry limits method is entirely orthogonal to this!

15.1.10. Avenues from Hermite–Pade´ constructions. As explained in §§ 3.3.7, 3.3.13, our proof in § 14 of Theorem C can be conceptually linked to the Hermite–Pad´e approximants to the logarithm function, used with the Hadamard product construction § 14.1. While products of three or more logarithms appear unreachable by our method here (by the numerology e3 &gt; 16), it could be worthwhile to attempt linear independence of more than a single pair of products of two logarithms, starting from the simultaneous Hermite–Pad´e approximation theory with several logarithms worked out explicitly in [RT86] and [DHKK22].

A more general scheme, such as we indicated on the most basic examples in § 3.3.3 and § 3.3.7, could be sought with forming the generating function of the special linear forms obtained from evaluating a regular sequence of functional Hermite–Pade´ approximants to a basic function. Beukers [Beu81, Beu84], using polylogarithms, and Pr´evost [Pr´e96], having ζ(3,1 + 1/y) for the basic function to be evaluated

- at the points of the form y = 1/n, each were able to interpret the Ap´ery sequences inside such a scheme. The former type was vastly generalized by Fischler and Rivoal [FR03]. It could be interesting to find a similar interpretation with simultaneous Hermite–Pade´ approximants for the simultaneous linear forms in ζ(2)


and L(2,χ−3) that we exploited in § 11. We note however that such generating function procedures far from always give rise to G-functions, even if the starting function for the Hermite–Pade´ approximation is algebraic [BC97b]; for the Pr´evost type, some non-examples related to zeta values are in [PR21, § 8].

Two other subjects that we have omitted here (in part, for reasons of space) are applications to non-rational algebraic arguments for the two logarithms, as well as p-adic logarithms. Another reason for omitting the later application is that, in this paper, we have emphasized the archimedean place as special when it comes to overconvergence. In [CDT24], we plan to write our holonomicity bound in a more general Arakelov adelic form over a global field.

Finally, speaking more broadly of holonomic explicit constructions by any method,

we remark that in many of the more intricate ones in the literature — such as in Zudilin’s work [Zud14] on simultaneous approximation to ζ(2) and ζ(3), and in Brown and Zudilin’s work [BZ22] on ζ(5) — progress towards a not-yet-attained irrationality goal is measured by setting up a complex set of parameters to maximize

the worthiness exponent limsup −log|logη−qp/q| . The latter is very far from faithfully measuring worthiness as a potential for applying in our framework of rational holonomy bounds.

- 15.2. Integral holonomic modules. Although N0 in Theorem 15.1.3 is effective, it is a wide open42 problem to precisely (in principle) determine the left-hand side set in (15.1.4). Moreover, as we have seen with a case as simple as [Hat98], the bound on N0 in the general property (15.1.4) is, in practice, very big. Our findings with


the Q x, 1−1x -integrality refinements in §§ 2.7, 2.8, see especially Remarks 2.7.6 and 2.8.2, seem to point towards a completely different approach to those of the cases of (15.1.4) whose holonomicity is recognized by Andr´e’s arithmetic criterion (Corollary 2.6.1). Our inspiration for hoping to reverse the proof logic in Remark 2.7.6 for the purpose of applying to similar other potential linear independence setups — many of them unproved conjectures — stems from the ideas of B´ezivin and Robba [BR89] which they used for reproving the Hermite–Lindemann–Weierstrass theorem as an application of Bertrandias’s arithmetic rationality criterion [Ami75, Th´eor`eme 5.4.6] (see also [BBR90] for a historical dissection of that proof); and, ultimately, the refinement of those ideas at the hands of Andr´e [And00a, And00b] and Beukers [Beu06], using the Chudnovskys’s theorem and the Fourier–Laplace duality between E- and G-functions, to reprove (and further refine) the qualitative Siegel–Shidlovsky theorem on special values of E-functions.

Let ∂ := x · (d/dx) be the multiplicatively invariant derivation. Consider (for simplicity here) an e´tale43 holomorphic mapping φ : D → C taking φ(0) = 0, and a vector b := (b1,...,br) ∈ [0,∞)r with |φ′(0)| &gt; eb

1+···+br. Consider the set D comprised of the formal power series of the shape

∞

xn

, an ∈ Z ∀n ∈ N (15.2.1)

f(x) =

an

r h=1[1,...,bi · n]

n=0

such that φ∗f ∈ O(D) is a holomorphic function on the disc. This is a module over the noncommutative ring Z[x,∂]: the derivation ∂ acts on the monomials by ∂(xn) = nxn, which preserves the integrality type in (15.2.1), while the chain rule with the ´etaleness of φ show that if f(φ(z)) is holomorphic, so also is

φ(z) φ′(z)

(f(φ(z)))′ = φ(z)f′(φ(z)) = (∂f)(φ(z)).

By construction, the Z[x,∂]-module D is embedded as a submodule of the ring Q x . Within this ambient ring, D contains the subring comprised of the α ∈ Z x

with φ∗α ∈ O(D). Let us denote this ring by O( V), for reasons related to [BC22] and our Remark 7.3.2, in which this ring is the ring of regular functions on the formal-analytic44 arithmetic surface we denoted V := V(φ). Then D is a module over the ring O( V). By Corollary 2.6.1, the field of fractions Frac(O( V)) is a finite

42Once again, the exception is the algebraic case fi(x) ∈ Q(x) ∩ Q x , in which case a finite computer search is at least in theory enough to finish off this problem in finite computational time.

- 43In other words: the derivative φ′ is nowhere vanishing on D.
- 44If φ extends to a holomorphic function on some open neighborhood of the closed disc D,


to match the convention in [BC22]. For applying the finiteness theorem [BC22, Theorem 9.1.1], this is not a restriction upon considering φ(z) := φ ((1 − ε)z) with an ε &gt; 0 small enough to still have | φ′(0)| &gt; eb1+···+br ≥ 1.

field extension of Q(x), and D⊗O( V)Frac(O( V)) is a finite-dimensional vector space over that field. Since furthermore D is preserved by the derivation ∂, there is a finite and Gal(Q/Q)-stable set of complex algebraic points Σ ⊂ Q → C such that

all elements of D ⊗O( V) Frac(O( V)) (and, a fortiori, all elements of Frac(O( V))) continue analytically as meromorphic functions along all paths in C ∖ Σ.

However, Bost and Charles proved a deeper finiteness theorem [BC22, Theorem 9.1.1]: the ring O( V) is a finitely generated Z-algebra. Moreover, their proof leads in principle to an effective algorithm for listing a finite set of generating elements for this Z-algebra. On the other hand, as shown by Remark 2.7.5 on the example b = (1) and φ(z) = 4z/(1 + z)2, where O( V) = Z[x,1/(1 − x)], the O( V)-module D is in general infinite. We hence tensor it with Q and consider DQ := D ⊗Z Q, which is a torsion-free module over O( VQ) := O( V) ⊗Z Q. The latter45 ring is a finitely generated Q-algebra but also, being of Krull dimension one and integrally closed in its fraction field, it has the added simplicity of being a Dedekind domain. A module over a Dedekind domain is finite and torsion free if and only if it is locally free of finite rank, if and only if it is projective and generically finite (where the latter means the finite-dimensionality of the induced vector space over the field of fractions). The content of Theorem 2.7.2 is that, in the previous example of b = (1) and φ(z) = 4z/(1 + z)2, the O( VQ)-module DQ is free of rank 2 with basis {1,log(1 − x)}. However, the content of Remark 2.7.4 is that, in the slightly modified example b = (1 + 1/100) and φ(z) = 4z/(1 + z)2 still having O( V) = Z[x,1/(1 − x)] and O( VQ) = Q[x,1/(1 − x)], the O( VQ)-module DQ is infinite while the O( VQ)[1/x]-module DQ[1/x] is once again free of rank 2 with basis {1,log(1 − x)}. Similar remarks apply to Theorem 2.8.4. In line with these we could ask:

Question 15.2.2. Can one effectively construct an h ∈ O( V) ∖ {0} so that:

(⋆) The module DQ[1/h] is locally free over the ring O( VQ)[1/h]? Are there natural verifiable conditions such that this holds even with h = x?

As remarked above, the rings O( VQ) and their localizations are Dedekind domains, and hence, since the O( VQ)[1/h]-module DQ[1/h] is torsion-free and generically finite, the local freeness in (⋆) is equivalent to the module being finite, and also to the module being projective. We will see why the insistence on effectivity is the important point for deriving irrationality proofs on x = 1/n special values of certain functions from the holonomic module D. The reason for such a connection is the same as with the Andr´e–Beukers (qualitative) refinement [And00a, And00b, Beu06] of the Siegel–Shidlovsky theorem being ultimately derived from a commutative algebra statement formally similar to (⋆):

Fact 15.2.3. The ring of E ⊂ Q x of E-functions with rational coefficients generates over the Laurent polynomial ring Q[x,x−1] an infinite free Q[x,x−1]-module E[1/x] = E ⊗Q[x] Q[x,x−1].

See [Beu06, Theorem 1.5] for the statement46 and [Beu06, proof of Cor. 2.2] for the mechanism. The inversion of x here is also necessary, just as we saw with (⋆) on

45This is a definition in our ad hoc notation here, which does not occur in [Bos20] or [BC22]. 46A theorem of Kaplansky, see [Bos20, § 4.1.2], states that over a Dedekind domain any module

which is projective and countably generated, but is not finitely generated, is a free module. Hence

the example b = (1+1/100) and φ(z) = 4z/(1+z)2. In the setting of E-functions, take

{(d/dx)j {(ex − 1)/x} : j ∈ N} as an example. This set generates an infinite Q[x]-module which localizes to a rank 2 free Q[x,x−1]-module with basis {1,ex}. The special role of x = 0 in the Andr´e– Beukers theory reflects the presence of transcendental E-functions like f(x) = ex whose minimal ODE does not have 0 for singularity, but yet the special value f(0) = 1 ∈ Q is rational.

There is a similar formal mechanism to [BR89, And00b, Beu06] for deriving linear independence proofs if Question 15.2.2 has a positive answer. Suppose h ∈ O( V) ∖ {0} is such that the localized O( VQ)[1/h]-module DQ[1/h] is locally free. Assume now additionally that, as in § 2.9, there is a contractible open neighborhood 0 ∈ Ω ⊂ D to which φ restricts as a univalent map, and such that φ−1(Σ) ⊂ Ω. Consider f(x) ∈ DQ and a finite, Gal(Q/Q)-stable set of complex algebraic points Sf ⊂ Q → C containing Σ, such that f(x) continues holomorphically along all paths in C ∖ Sf. Assume furthermore that those various analytic continuations end up taking on at least two distinct values at the point x = 1/n.

Now suppose n ∈ Z ∖ {0} obeys the following restrictions:

- (1) φ−1(1/n) ⊂ Ω;
- (2) 1/n ∈/ Sf;
- (3) All analytic continuations of the element h in C1 ∖ Σ take nonzero values at the point 1/n.


Then the special47 value f(1/n) satisfies an irrationality property as in (15.1.4): either f(1/n) ∈/ Q, or else f(1/n) is divergent.

The point is formally the same as in [Beu06]. There is a non-zero polynomial Qf ∈ Z[x] ∖ {0} such that {Qf = 0} = Sf and Qf(x)f(x) continues holomorphically along all paths in C ∖ Σ. If f(1/n) = p/q were rational, the local univalence property (1) in our setup from § 2.9 would apply to the function

f(x) − f(1/n)

1 − nx ∈ Q x , with Σ1 := {s ∈ Σ : φ−1(s) = ∅} and Σ0 := {1/n} ∪ (Σ ∖ Σ1) and Σ of Proposition 2.9.3 augmented by Σ ∪ {1/n}, to derive that

f(x) := Qf(x)

∂j f(x) ∈ DQ, for all j ∈ N. (15.2.4) The assumptions (⋆), (2), and (3) imply that the functions (15.2.4) generate a finite C(x)-module, as well as a finite C 1− 1nx -module. Hence L( f) = 0 for some nonzero linear differential operator L over C(x) which is non-singular at the point x = 1/n. But this conflicts with our condition that f has some analytic continuation F, necessarily also a solution of the ODE L( F) = 0, such that x = 1/n is a meromorphic pole of F(x).

the Q[x, x−1]-freeness of E[1/x] reduces to the freeness of all its finitely generated Q[x, x−1]submodules, that is to [Beu06, Theorem 1.5].

47This is meant as Q x series evaluated at x = 1/n; hence the usual dichotomy with “either irrational or divergent.” We can, however, say here the more precise conclusion of irrationality of the value f(1/n) ∈ C, well-defined by analytic continuation from x = 0 staying within the univalent leaf Ω ⊃ {0, 1/n}. An inclusion into a Ball–Rivoal framework of special values beyond the disc of convergence for certain G-functions has been recently achieved by Fischler and Rivoal [FR21].

This puts some prize on constructing an element h ∈ O( V)∖{0} for the finiteness property (⋆) in Question 15.2.2. As a simple example, if h = 1 or even just h = x (analogously to the Andr´e–Beukers Fact 15.2.3 and the discussion preceding it) is admissible for the bivalent map φ(z) = 8(z + z3)/(1 + z)4 of Basic Remark 2.11.1 and the [1,...,n]2 denominator type (b = (1,1)), that by itself would suffice — in lieu of the full Conjecture 2.8.1 in that context, which could be more difficult to embed Remark 2.8.2 into the above discussion, and conclude at one stroke the irrationalities Li2(1/n) ∈/ Q for the remaining values n ∈ {−4,−3,−2,2,3,4,5}. Indeed, on this example, an easy computation (see, for example, [Rob68]) gives O( V) = Z[x,1/(1 − x)] with Σ = {0,1,∞}, and for Ω we can take any open neighborhood of (−1,1) in D that is small enough to have φ−1(φ(Ω)) = Ω.

48

## 15.3. Quantitative aspects of linear independence. As is usual

in transcendental number theory, our linear independence proofs in this paper can in principle by promoted to quantitative lower bounds on the linear forms in the relevant periods. In this case, however, the transition is not straightforward and requires a substantial amount of added work that we decided to not engage with in the present paper. The discussion in § 3.3.3 points to a first methodological clue for making such a transition. We plan to turn to this in a future work.

### 15.4. The structure ring. It would be interesting to clarify the scope of arithmetic characterization theorems of the kind of Theorem 2.7.2 (on log x) and Theorem 2.8.4 (on log2 x), and of the more precise Conjecture 2.8.1 on the [1,...,n]2 layer G-functions on P1 ∖ {0,1,∞}. One could for example ask how much of the multiple polylogarithm ring § 10.3 may be captured in arithmetic algebraization terms. The following question falls short of our methodology:

Question 15.4.1. Consider H to be the Q(x)-vector space generated by functions f(x) of the form

∞

xn [1,...,n]3 ∈ Q x , an ∈ Z ∀n ∈ N (15.4.2)

an

f(x) =

n=0

arising from G-functions of geometric origin on P1 ∖ {0,1,∞}. Is H finite dimensional?

The universal map φ : D → C∖{1} taking φ(0) = 0 and satisfying φ−1(0) = {0} is λ. Since 16 &lt; eτ = e3, our methods have nothing directly to say about Question 15.4.1; we do not even have a guess as to what the answer might be. (To contrast, for the denominator types — for example — [1,...,n]2[1,...,n/2]

or 8k=1[1,...,n/k], Corollary 2.6.1 proves that the corresponding G-functions on P1 ∖ {0,1,∞} form a finite-dimensional space, although it is probably quite

difficult to determine these spaces, even conjecturally.)

We emphasize that the problem does not necessarily become any easier even when τ = 0; one can ask for which α ∈ Q the Q(x)-vector space generated by algebraic power series f(x) in Z x on P1 ∖{0,α,∞} is infinite. This space is finite when α &gt; 1/16, and infinite when α = 1/16, where one can construct such functions by writing modular functions with integer coefficients (on congruence subgroups) in terms of x = λ/16. The main result of [CDT21] was to show that all such f(x)

48Except for Andre´’s transcendance sans transcendance [And00a, And00b] applying the arithmetic theory of G-functions to recover the Siegel–Shidlovsky theorem on E-functions.

arise in this way. But as soon as α &lt; 1/16, we have no methods to understand this problem, or even to determine whether there exists a single non-rational function in H. One can, however, leverage the α = 1/16 example to show that for certain templates with τ &gt; 0, the space of G-functions is infinite dimensional.

- Proposition 15.4.3. Let H denote the Q(x)-vector space generated by functions f(x) of the form


∞

xn [1,...,2n]2 ∈ Q x , an ∈ Z ∀n ∈ N (15.4.4)

f(x) =

an

n=0

arising from G-functions of geometric origin on P1 ∖{0,1,∞}. Then H is infinite dimensional.

Proof. Let g(q) ∈ Z q be a modular function on X0(N) which is holomorphic away from the cusps. Then, writing f(q) as a function of x = λ/16, we find that

g(x) ∈ Z x

is an algebraic function on P1 ∖ {0,1/16,∞}, and the space of such g(x) is infinite dimensional over Q(x) (by taking larger and larger N). Now let

xn 2n n

1 1 1 1/2 1/2

x 16

h(x) = 3F2

;

2.

=

The function h(x) has denominator type τ = [1,2,3,...,2n]2 and is a G-function of geometric origin over P1 ∖ {0,16,∞}. Now the Hadamard products

f(x) = g(x) ⋆ h(x) lie in H and also generate an infinite dimensional space over Q(x). □

Note that the numerology in this case corresponds to e4 &gt; 16.

- 15.5. Algorithmic Questions. Given an ODE of geometric origin, one can generally always give a bound on the denominator type. However, determining the precise growth of the denominators appears to be difficult in general. Two enlightening examples can be given as follows. In [Coo12], the following example is considered. Let


∞

4

(1 − q7n) (1 − qn)

x = q

,

n=1

which is a Hauptmodul for X0(7). There is a corresponding uniformizer for X0(7)+ as follows:

x 1 + 13x + 49x2

y =

. If we now take the weight 2 Eisenstein series

7E2(τ) − E2(7τ) 1 − 7

= 1 + 4q + 12q2 + 16q3 + 28q4 + ...

E =

and then write it in terms of y, we get an order three ODE without singularities on P1 ∖ {0,1/27,−1,∞}, given explicitly by LHA(x) = 0 with

d2 dx2

d3 dx3

L = x2(1 + x)(−1 + 27x)

+ 3x(−1 + 39x + 54x2)

d dx

+ (−1 + 86x + 186x2)

+ 4(1 + 6x).

If one considers the non-homogenous version LH(x) = −1, then there exists a holomorphic solution H(x) which is overconvergent beyond the cusp 1/27. This solution is of modular origin, namely, there exists a weight 4 modular form whose triple (Eichler) integral gives rise to H(x)/HA(x) written in terms of the parameter q. What is unusual about this example is that the weight four form is meromorphic rather than holomorphic; it has the form h/E for the unique Hecke eigenform h ∈ S6(Γ0(7),Q), and so h/E has poles away from the cusps. But perhaps more surprisingly, the form h/E is magnetic in the sense of [BZ19]; that is, if h/E = anqn then n|an for all n. As a consequence, the holomorphic solution H(x), which from all appearances (and in light of the three integrations required to construct H(x)) one should expect to have denominator type τ = [1,2,...,n]3, actually has denominator type τ = [1,2,...,n]2. This is not at all apparent from the ODE, and it is not clear whether there is an algorithm to compute this a priori. As a curious consequence, it also means that the irrationality of the Ap´ery limit associated to Cooper’s sequence is amenable to our methods; however, since the corresponding constant appears to be π2/42, we have not pursued this!

The second example which highlights the difficulty in computing denominator types is as follows. Associated to Ramanujan’s modular form ∆ = τ(n)qn, one can write down an ODE with a non-homogeneous solution corresponding to the Eichler integral τ(n)n−11qn. One expects that the denominator type of the resulting function will be [1,2,...,n]11. If one can prove that it is not of the form An[1,2,...,n]10, however, then one would have proven that there exist infinitely many ordinary primes for ∆, a somewhat notorious open problem.

- 15.6. The Gelfond–Schnirelman topic. Recall the numerology of the very basic special case of Theorem 2.7.10 on which we based our arithmetic characterization of the logarithm: the slit plane domain Ω := C ∖ [1,∞) has conformal mapping radius ρ(Ω,0) = 4 with Riemann map φ(z) = 4z/(1 + z)2, and it admits the


transcendental analytic function log(1 − x) = − ∞n=1 xn/n whose denominator type can be expressed into the form (2.7.8) with r = 1 and b1 = 1. We have (2/3)log 4 = 0.924196... for the right-hand side of (2.7.9) in this example.

This broaches another popular topic that was considered [Chu83a, § II], [FW08, pages 493–494], presumably for its methodological relevance, by several of the creators of the arithmetic theory of G-functions that we described in § 15.1. This is the old idea of Gelfond and Schnirelman who observed in 1936 that some prime counting lower bound π(X) &gt; (log 2)X/log X for all X ≫ 1 follows at one stroke just by re-

marking upon the pointwise ≤ 4−n integrand in [1,...,2n+1] 0 1(t−t2)n dt ∈ N&gt;0. Using the functional bad approximability property § 3.3.7 of log(1−x) (the normal-

ity of the Hermite–Pad´e table), the use of the prime number theorem in the proof of Theorem 2.7.2 can be turned around to devise a Gelfond–Schnirelman style el-

ementary proof of the integrated prime counting function estimate 1 X ψ(t)dt &gt; (4/3)log 2 · X2/2, for all sufficiently big X. The coefficient here is slightly better

than Chebyshev’s log 21/231/351/530−1/30 = 0.921292..., and now the point is that this proof is not really new: it is an isomorphic argument to Bombieri, Nair,

and Chudnovsky’s opening estimates which they got from using the discriminant49 polynomial in the multivariable method; see [Chu83a, page 94], and note that the Cauchy determinant from the proof of [Nai82, Theorem 1] is none other than the Hankel determinant of the function log(1 − x) as applied to our Remark 1.2.5. As the logic of the prime number theorem can be reversed in every single one of our arithmetic holonomy bounds, one cannot help but be curious about the denominator arithmetic in “asymptotic near-misses” of our holonomy bounds.

- 15.7. A historical note and acknowledgments. We originally conceived of our new approach to irrationality in 2020, starting with an easy proof of the irrationality of the 2-adic avatar of ζ(5) (which now we finally exposit in a companion paper [CDT24]), and even during that year we realized with the help of [Zag09]


that the method could apply in principle to L(2,χ−3). However, at the time, the holonomy bounds that we could prove following [And89, § VIII] were totally insufficient, as explained in § 2. Our first serious improvements — such as (2.2.3) — over Andr´e’s holonomy bound (supT log |φ|)/(log |φ′(0)| − τ) were still insufficient for this rather (as it seemed back then!) elusive application, but we found

- them nonetheless to carry a certain asymptotic precision which was the key to the proof [CDT21] of the unbounded denominators conjecture (the case τ = 0 of algebraic functions). The paper [BC22] cites [CDT21] as a significant influence. In turn, [BC22], which implicitly already has the bound (2.2.5), has clearly been a crucial inspiration for our present paper, and (in part) it was by trying to synthesize our ideas with those of [BC22] that lead to the optimal holonomy bounds here.


The whole § 8.1 is due to Fedja Nazarov. We are grateful to him for explaining to us the precise analytic comparison between the Bost–Charles integral and the rearrangement integral. Remark 6.0.16 is based on a discussion with Samuel Goodman.

In addition, we would like to thank a number of people for conversations throughout the past four years on ideas related to this paper, including Yves Andr´e, JeanBenoıˆt Bost, Alin Bostan, Fran¸cois Charles, David and Gregory Chudnovsky, Tom Hutchcroft, Javier Fr´esan, Lars Ku¨hne, Peter Sarnak, Umberto Zannier, Wadim Zudilin.

Appendix A. Choosing a contour Recall (9.0.1) the function h defined as follows:

∞

∆(2τ) ∆(τ)

λ λ − 1

(1 + qn)24 = −256 ·

, q = e2πiτ. (A.0.1)

= −256q

h := λ +

n=1

For any biholomorphic map ψ : D → Ω ⊂ D with ψ(0) = 0, let φ = h(ψ(x)). Our task is to choose a function ψ for which:

(1) The image of ψ inside D avoids all preimages of the point −1/72 under h except for the one preimage 0.0000541... ∈ R. (This is the only preimage on the real line.)

49In Bombieri’s case, this inquiry led to the re-discovery of the Selberg integral and, bearing with this for the true mathematical fruit, the historic proof of the Dyson–Mehta conjecture along with cases of the Macdonald conjectures. This is the story recounted in [FW08, §§ 1.2, 1.3].

(2) The quantity (compare equation (7.0.3))

log |φ(z) − φ(w)|µHaar(z)µHaar(w) log |256ψ′(0)| − τ(b;e)

T2

(A.0.2) is as small as possible, for a certain explicit constant

16603 3920

27 80

191 49

τ(b;e) =

=

+

.

Here log |ψ′(0)| is the conformal radius of Ω. The friction here is that we want the denominator of (A.0.2) to be large, and so Ω ⊂ D to be large; at the same time, the function h(z) has asymptotic growth

1 2π2q2(1 − |z|)

log |h(z)| ∼

- as z varies in a straight line from 0 to the cusp e2πiα where α = p/q and q is odd.

(All of this follows easily from the fact that h is a modular function of level Γ0(2).) In order to choose Ω, it is instructive first to examine the topography of h. The shaded region in Figure A.0.3 indicates the |z| ≤ 1 for which |h(z)| ≥ e20, the level sets |h(z)| ∈ {1,e4,e8,e12,e16}, and then finally level sets |h(z) + 1/72| = 1/200 around the preimages of −1/72. (The two types of level sets can be distinguished by whether any connected component has a subsequence tending towards the boundary or not.) The basic idea for constructing a Ω is to choose a circle centered at the origin with radius avoiding the preimages of −1/72 in the vicinity of z = ±i, and then to (approximately) remove from Ω the following:

- (1) The intersection of this circle with a horoball near z = 1.
- (2) Slits from this circle to the remaining preimages of −1/72 along the (approximate) horoball in the vicinity of z = −1.


The Riemann mapping theorem guarantees the existence of a ψ(x) for any such region Ω. However, we additionally want to choose ψ(x) in an explicit form as follows in order to be able to rigorously estimate (A.0.2). Thus in practice we choose simple explicit functions which approximate this region. The construction of Ω is very much bespoke, and it is completely unclear (to us!) how to actually minimize (A.0.2) over all Ω, except to say from our experience that we believe our construction is not a long way from being optimal. Our ultimate choice of Ω is displayed in Figure A.4.5 (which also has a more detailed topographic map of log |h(z)|).

- A.1. Preliminaries on Lunes. Let D(c,R) denote the disc of radius R centered


- at c. Fix c &gt; 1, and consider the map


(c2 + 1) + (c2 − 1)z (c2 − 1) + (c2 + 1)z

f(z,c) = z ·

.

This map has the following property; it is a conformal map from the lune L(c) consisting of

c2 + 1 c2 − 1

2c c2 − 1

L(c) := D ∖ D ∩ D −

,

- to the unit disc sending z = 0 to 0. That is, the unit disc minus the intersection of two discs which intersect at |z| = 1 at right angles. (This guarantees the existence


Figure A.0.3. The shaded region consists of |z| ≤ 1 with |h(z)| ≥ e20 near the cusps z = e2πip/q with q odd. The other curves are the level sets |h(z)| ∈ {1,e4,e8,e12e16}, as well as the level sets |h(z) + 1/72| = 1/200 around the preimages of −1/72. The connected components of the former level sets are distinguished from the latter by containing subsequences converging to the boundary.

of an explicit and elementary conformal map). The “innermost” point of the right circle is the point

c2 + 1 c2 − 1

c − 1 c + 1

2c c2 − 1

= −

−

+

.

In the limit c → ∞, this point tends to −1, and the region L(c) tends to the entire disc, and f(z) tends to z. The function f(z) has an explicit inverse map as follows:

z(1 + c2) − 1 − c2 + (1 + c2)2(1 + z)2 − 16c2z 2(c2 − 1)

, (A.1.1) and hence the conformal radius of L(c) is

h(z,c) =

c2 − 1 c2 + 1

. (A.1.2)

- A.2. Gobbles. We do not use the contours of this section in the proofs of Theorems A or C, having replaced them by a combination of lunes with the slits considered in § A.3 below. However, they are used in the proof of Theorem 2.8.4 in § 6.8. Moreover, preliminary versions of our argument did employ them, and they do provide convenient contours on which to provide benchmarks for other examples, and are also more flexible than our somewhat custom use of slits.


Suppose we wish to remove two symmetrically opposite discs, not necessarily of equal sizes. There is no easily expressible simple conformal map in this case. However, as a first approximation, we can first remove one disc, and then remove the other. We define

Gob(z,e,f) := h(−h(z,f),e). Using equation (A.1.1), it has a somewhat messy but completely explicit form. Definition A.2.1. The gobble inside D with parameters r ∈ (0,1], e ∈ (1,∞], and f ∈ (1,∞] is the image of D = D(0,1) under the map

Gob(r,e,f) : D → C, z  → r · Gob(z,e,f).

One key property is that, for a wide range of parameters, the gobble is visually indistinguishable from the complement in D(0,1) of two discs, while at the same time being much more explicit and thus easier to compute with. From the explicit formula, we easily obtain:

Lemma A.2.2. The conformal radius of Gob(r,e,f)(D) centered at z = 0 is equal to

(e2 − 1)(f2 − 1) (e2 + 1)(f2 + 1)

r ·

.

- A.3. Slits. For a real number r ∈ (0,1), a conformal isomorphism (D,0) −→≃ (D ∖ (−1,−r],0)


is given by the function Slit(z,r) defined by the following formula:

(r + 1)2 − 2(r − 1)2z + (r + 1)2z2 + (1 + r)(−1 + z) (1 + r)2 − 2(1 − 6r + r2)z + (1 + r)2z2 8rz

8r(1 − r)2 (1 + r)4

4(1 − r)2r(3 − 14r + 3r2) (1 + r)6

4r (1 + r)2

z2 +

z3 + . . . .

z +

=

(A.3.1)

In particular, the conformal radius of D ∖ (−1,−r] at the origin is equal to |Slit′(0,r)| =

4r (1 + r)2

. (A.3.2)

We include a sketch of the derivation of the map (A.3.1). The starting point is to remark that the rational transformation

z  → z/(1 + z)2, 0  → 0; −1  → ∞; 1  → 1/4; −r  → −r/(1 − r)2,

1 − 2z + √1 − 4z 2z

with inverse z  →

,

takes our slit disc D ∖ (−1,−r] conformally isomorphically onto the z  → 1/z image of P1 ∖ −(1 − r)2/r,4 . Now a line segment [A,B] ⊂ R has transfinite diameter ([∞]-capacitance) equal to a quarter of its length. This already proves the formula (A.3.2) on the conformal size, for the complement in P1 = C ∪ {∞} of a contractible compact K ⊂ C is a topological disc whose Riemann mapping radius from ∞ is equal to the reciprocal of the transfinite diameter of K. For the actual Riemann map (A.3.1), we continue further by observing that the inverse Riemann

map from ∞ for a segment complement P1 ∖[A,B] in the Riemann sphere is given by a square root function:

P1 ∖ [A,B] −→≃ H, z  → i (z − A)/(z − B), ∞  → i,

A + Bz2 1 + z2

, i  → ∞.

with inverse z  →

Following this through by the Cayley transform z  → (z−i)/(z+i), H −→≃ D, whose inversion is z  → i(1+z)/(1−z), we arrive at the composed Riemann map (A.3.1).

- A.4. Combining multiple slits and lunes. Suppose we wish to remove four slits and, additionally, a lune. There is no easily expressible simple conformal map in this case. However, both the conformal maps in (A.1.1) and (A.3.1) have the property that they are well–approximated by the identity map z  → z for “most” points in the circle (namely, the points away from the lune and the slits, respectively). Thus one very primitive way to construct such maps is simply to compose these maps in succession. To this end, we consider the following function: G(z) := −R·h −e2πiθ1 · Slit e2πiθ2 · Slit e2πiθ3Slit e2πiθ4 · Slit (z, r1) , r2 , r3 , r4 , c .


We fix the first parameter R = 77/100 to ensure that the initial circle only contains preimages of −1/72 in the horoball around −1, and indeed that there are only 4 such preimages that we need to exclude. We also fix the lune parameter c = 75/10 which measures the (approximate) horoball we remove near z = 1. The angle parameters θi allow us to “line up” the slits so that they include these preimages, and the length parameters ri allow us to minimize the lengths of these slits so they do not go beyond the preimages we wish to exclude. The final choice of parameters is as follows:

77 100

75 10

R =

, c =

,

91 100

6188 10000

55515 100000

772 1000

(A.4.1)

r1 =

, r2 =

, r3 =

, r4 =

,

7977 100000

11543 100000

3525 100000

783 10000

, θ4 = −

θ1 =

, θ2 =

, θ3 =

.

These parameters are chosen from an ad hoc computation making the ends of the slits as close to the four parameters as possible. Since it is not possible (numerically) to choose these parameters so that the bad preimages lie exactly on these slits, we finally define

995

1000 · z . (A.4.2) By restricting to this open disc, we are removing not simply (curved) slits but open regions, which enables one to easily prove that the bad preimages are excluded. It is simple enough to compute that the conformal radius of ψ(z) (using (A.1.2) and (A.3.2)) and it is equal to

ψ(z) = G

4

c2 − 1 c2 + 1 ·

4ri (1 + ri)2

995 1000 · R ·

|ψ′(0)| =

(A.4.3)

i=1

5448339453535586608000000000 8658833407565631122430056127

= 0.6292232680...

=

Recall that h : D → C is given by −256q ∞n=1(1 + qn)24 with q ∈ D. The parameters ri and θi are chosen above to ensure that the following holds:

Lemma A.4.4. The map φ := h ◦ ψ : D → C has a unique preimage of −1/72.

Proof. There is a preimage with x = 0.0000541829.... But one can determine (to any precision) the other preimages by passing back to H and then the preimages are obtained by the action of Γ0(2). The preimages in the region (approximating a horoball) near z = ±i have absolute value at least

77 100

0.782767... &gt; R =

.

The closest other preimages lie near the horoball at z = −1; but the precise choice of the parameters ri and θi ensure that they lie outside image of ψ as can be confirmed by a simple numerical computation. □

The contour ψ(T) is drawn in Figure A.4.5. The asymmetry is due to our using four successive compositions of single slit maps, rather than having all four slits taken out at once.

Figure A.4.5. The image of |z| = 1 under ψ(z) together with preimages of −1/72 under h : D → C, together with level sets for log |h| at values in an arithmetic progression; the color scheme transitions between yellow for large positive values of log |h(z)| and blue for large negative values.

- Remark A.4.6. Our choice of constants reflects merely the principle of finding an example “which works” rather than is the most aesthetically pleasing. There is no doubt some scope for improvement but since it is not necessary we have not tried to optimize these choices — we expect improvements in either respect would anyway be quite modest. △


### A.5. A contour for the L(2,χ−3) problem. With our specific choice of ψ(z) as in Definition A.4.2, we now define

φ(z) = h(ψ(z)),

which is uniformly continuous on D, and which is explicit enough as to be amenable to rigorous numerical estimates. We then finally obtain the estimate

log |φ(z) − φ(w)|µHaar(z)µHaar(w) = 11.844... and thus (A.0.2) is bounded above by

T2

11.845 log 256 ·

= 13.9938.... &lt; 14.

5448339453535586608000000000 8658833407565631122430056127 −

27 80

191 49

+

(A.5.1)

- Remark A.5.2 (Bounds without integrations). Even with all our improvements, the best bound we could achieve before integrations, for either Theorems A or C, was also above 9; we give some of the numerics now. Consider the following basic


application of Theorem 2.5.1. We consider the functions Ai(x) for i = 1,...,9 in the P1 ∖ {0,1,∞} domain. (Here the first five functions are given explicitly in § 10, and the four functions A6(x),...,A9(x) correspond to B6(z),...,B9(z) via the transformations of that section. Note that these last four functions only exist if there is a Q-linear relation between our three periods.) Consider Theorem 2.5.1 for

t

0 1 1 1 1 1 1 1 1 0 0 1 1 1 1 1 1 1

, hence

b :=

σ1 = 0, σ2 = 1; σ3 = ··· = σ9 = 2, and

1 · 0 + 3 · 1 + (5 + 7 + 9 + 11 + 13 + 15 + 17) · 2 81

157 81

τ(b) =

=

.

- As explained in Remark 9.0.20, if we use the same contour as given in Definition A.4.2 except pulled back to the X(2) domain, both the integral and the conformal radius terms are doubled. Equivalently, they remain the same and the τ term is halved. Hence the corresponding bound we obtain in this case is:


11.844... 5.081... − 2 · 157/81

= 9.833... &lt; 10. (A.5.3)

which comes close but is not a contradiction because this term is not less than 9. While this can be refined slightly (using the Bost–Charles integral and modifying the contour), it seems unlikely that one may reach a direct contradiction by our methods without involving added integrations; see Examples 7.4.9 and 7.5.9. △

### A.6. A contour for the logarithm problem. We could literally use the same contour as above to complete the proof of Theorem C, except with a somewhat worse constant. Following the arguments of Section 14.4, it would suffice to find the ε such that the image of φ above excludes the regions where z is not too small and h(z) lies in D(0,ε2/16) and also where h(z) lies outside D(0,ε−1). This leads to a choice of ε somewhere between 107 and 108. However, a compromise between

optimizing over various conformal maps and using the same map as above is just to write down simple lunes: If we take

ψ(z) = −

- 3

- 4


23 10

h z,

of conformal radius 1287/2516, then the image of ψ(z) avoids all the required discs as well as the regions where |h(z)| ≥ 106 and |h(z)| ≤ 10−122−4 (except for the preimages near z = 0). In this case, we obtain the bound

log |φ(z) − φ(w)|µHaar(z)µHaar(w) ∼ 9.963... &lt; 10, (A.6.1)

T2

and we have the very easy bound 10

= 16.103... &lt; 17 (A.6.2)

1287 2516 −

1032659 242760

log 256 ·

which we use for the proof of Theorem C in § 14.5. In comparison, we may also estimate the rearrangement integral

1

2t · (log |φ(e2πit)|)∗ dt ∼ 9.972... (A.6.3)

0

which also suffices to prove Theorem C, this time via Theorem 6.0.2 with only the trivial partition of [0,m].

A graph of the image of ψ(z) together with the regions where |h| ≥ 106 and |h| ≤ 10−122−4 is given in Figure A.6.4

Appendix B. A dynamic box principle In this appendix we give a short new proof of the basic holonomy bound

2T(φ) log |φ′(0)| − b1 − ··· − br

m ≤

, (B.0.1)

under the condition of the positive denominator, for a Q(x)-linearly independent set of formal functions f1,...,fm ∈ Q x of the types (2.6.2) and such that φ;φ∗f1,...,φ∗fm ∈ M(D) are simultaneously meromorphic on a neighborhood of the closed unit disc D. Here,

T(φ) :=

1 ρ

log+ |φ|µHaar +

log

T

ρ∈D poles of φ

(B.0.2)

is the Nevanlinna characteristic of the meromorphic mapping φ (the meromorphic poles being taken with their multiplicities).

This is based on the idea of Perelli and Zannier [PZ84] with a dynamic box principle such as they formulate with their Lemma 1 of loc.cit. It may be considered as a more elementary form of Bost’s technique in § 7, to which it is both an introduction and an alternative, and to our companion paper [CDT24], where these ideas are pursued further. We divide the proof into three steps according to the dissection in § 2.12.

Figure A.6.4. The image of |z| = 1 together with the images of the level sets |z| = k/10 and arg(z) = 2πk/32 for integers k, together with the regions with |h| ≥ 106 and |h| &lt; 10−122−4 (distinguished by the angle of the shading)

- B.1. Evaluation module. Suppose we have a Q(x)-linearly independent set of functions f1(x),...,fm(x) ∈ Q x of the type (2.6.2) such that φ(z) ∈ C z , as well as each power series fi(φ(z)) ∈ C z , are germs of meromorphic functions on a neighborhood of the closed unit complex disc |z| ≤ 1. (Having this slightly bigger disc is no loss of generality upon replacing φ(z) by φ(ρz) for some ρ &lt; 1 still having


ρ|φ′(0)| &gt; eb

1+...+br.) We introduce two positive integer parameters D and T, and we consider the collection

 

 

D−1

ci,jxj, ci,j ∈ [0,T) ∩ Z

ID(T) :=

(Q1,...,Qm) ∈ Z[x] : Qi(x) =

,





j=0

(B.1.1) of cardinality

#ID = TmD. (B.1.2)

By the assumed Q(x)-linear independence of the m formal power series fi(x) ∈ Q x , the Z-module evaluation map

ψD : Z[x]⊕degm&lt;D → Q x , (Q1,...,Qm)  →

is injective. Hence, the image

m

Qi(x)fi(x) ∈ Q x (B.1.3)

i=1

OD := ψD(ID) ⊂ Q x

under this map also has cardinality

#OD = #ID = TmD. (B.1.4) In the free Z-module (B.1.3) of rank mD, we define the vanishing filtration jumps

rD(n) := dimQ ψD−1 (xnQ x ) ⊗ Q ψD−1 xn+1Q x ⊗ Q . (B.1.5) They are in {0,1}, because the linear injective map ψD induces a linear injection

ψD−1 (xnQ x ) ⊗ Q ψD−1 xn+1Q x ⊗ Q → xnQ x xn+1Q x ∼= Q · xn into a one-dimensional Q-vector space. On the other hand, we have

∞

rD(n) = dimQ ψD−1Q x = mD. (B.1.6) Hence there is a size-mD set of possible x = 0 vanishing orders

n=0

m

n ∈ N : ∃(Q1,...,Qm) ∈ Z[x]⊕degm&lt;D, ordx=0

Qi(x)fi(x) = n

(B.1.7)

i=1

= 0 ≤ u(1) &lt; u(2) &lt; ··· &lt; u(mD)

for our auxiliary functions. They depend only on the module (B.1.3) — in other words, on f1,...,fm and the parameter D, — but not on the parameter T, which remains free to select in the following. (The parameter T will be taken to be any sufficiently big integer in dependence of the filtration jumps (B.1.7).)

This fulfills step (i) of § 2.12.

- B.2. Box principle. For step (ii), we measure up the tendency of the Taylor series of the auxiliary function F(x) to depend recursively on its string of initial


coefficients under the critical condition |φ′(0)| &gt; eb

1+...+br.

We can upper-estimate the output cardinality #OD by a product mDp=1 γp, where γp is an upper estimate on the largest possible number of distinct xu(p) coefficients βu(p) ∈ Q in any set of output functions F(x) = ∞k=0 βkxk that share a common string (β0,β1,...,βu(p)−1) for their preceding coefficients:

∀(β0,...,βu(p)−1) ∈ Qu(p),

 

u(p)−1

m

βkxk

Qi(x)fi(x) −

β ∈ Q : ∃(Q1,...,Qm) ∈ ID,

#



i=1

k=0

= βxu(p) + O xu(p)+1 ≤ γu(p)

- At this point, the integrality condition (2.6.2) is used to remark that all such rational numbers β ∈ Q belong in fact to a Z-module given by the requisite denominators type:


1 [1,...,b1u(p)]···[1,...,bru(p)]

β ∈

## Z.

Hence, if Ap ∈ R&gt;0 is such that any two such coefficients β differ by some real number in [−Ap,Ap], then we can take

γp := 1+2Ap ·[1,...,b1u(p)]···[1,...,bru(p)] = 1+Ap ·e(b

1+...+br)u(p)+o(u(p))+O(1)

### (B.2.1)

as a total bound on the output possibilities of βu(p) given (β0,...,βu(p)−1). This step emulates the dynamic box principle of Perelli and Zannier [PZ84, § 2 Lemma 1].

- B.3. Diophantine analysis of the lowest order coefficient. The bound for Ap comes analytically from using the simultaneous meromorphic uniformization map φ. Consider φ = v/u any representation of φ as the quotient of two convergent power series u and v on D such that u(0) = 1. Let h be a convergent power series on D such that h(0) = 1 and hfi is holomorphic for each i = 1,...,m. Let us write n := u(p) for the following. Any two output functions F1(x) and F2(x) as above whose x = 0 Taylor series coincide up to O(xn), and whose respective xn coefficients are β(1) and β(2), will have


V (z) := h(z)u(z)D · (F1(φ(z)) − F2(φ(z)))

holomorphic (convergent) on a neighborhood of the closed unit disc D, and with leading order term φ′(0)n(β(1) −β(2))zn +O(zn+1) expressible as a |z| = 1 contour integral by Cauchy’s formula:

V (z) zn+1

φ′(0)n(β(1) − β(2)) =

µHaar. (B.3.1)

T

Estimating by the supremum of the integrand, we can take for our Ap the upper bound on the bottom row of

β(1) − β(2) ≤ |φ′(0)|−n · sup

|V |

T

D

≤ |φ′(0)|−u(p) · T sup

|h · φ∗fi| =: Ap,

max(|u|,|v|)

· mD · sup

T

T

(B.3.2) used with n := u(p).

We get for the mDp=1 γp output possibilities the upper estimate TmD = #OD

mD

1 + T exp − log |φ′(0)| − b1 − ··· − br + o(1) u(p)

≤

p=1

log max(|u|,|v|) + log D + Om,h(1) .

+ D sup

T

At this point, we look at the last inequality asymptotically in T → ∞, or more concretely, we select a T so big that all mD factors of the product are ≥ 2. Using the trivial inequality 1+x ≤ 2x for x ≥ 1 and canceling the common ensuing TmD from both sides, we get (after taking the logarithm)

mD

− log |φ′(0)| − b1 − ··· − br (1 − o(1))

u(p) + mD2 sup

log max(|u|,|v|) + O(D log D)

T

p=1

≥ −mD log 2 − Om,h(D).

As 0 ≤ u(p) &lt; u(2) &lt; ··· &lt; u(mD) are a strictly increasing sequence of nonnegative integers, we have

mD−1

mD

mD 2

u(p) ≥

. (B.3.3)

n =

p=1

n=0

We derive (1−o(1))

mD 2

log |φ′(0)|−b1−···−br ≤ mD2 sup

log max(|u|,|v|)+Om,h,1(D), (B.3.4)

T

which in the D → ∞ asymptotic filters down to the arithmetic holonomy bound m ≤

2supT log max(|u|,|v|) log |φ′(0)| − b1 − ··· − br

. (B.3.5)

This is true for any meromorphic quotient representation φ = v/u with u(0) = 1. A well-known lemma of Nevanlinna (cf. [Nev70, § VII.1.4] or [Gol69, § VII.5]), based on the canonical Blaschke products and the canonical decomposition log = log+ −log− in the Poisson–Jensen formula, constructs on the open disc D a quotient representation φ = v/u with u(0) = 1 and with both supD |u| and supD |v| bounded by exp(T(φ)). Dilating the radius a little bit, we get for any ε &gt; 0 a quotient representation φ = v/u, now on some neighborhood of the closed disc D as required in the above analysis, with supT |u| and supT |v| bounded by exp(T(φ) + ε). This concludes the proof of the bound (B.0.1). □

References

[AB95] Ahmad Abbes and Thierry Bouche, The´or`eme de Hilbert-Samuel “arithm´etique”, Ann. Inst. Fourier (Grenoble) 45 (1995), no. 2, 375–401. 98

[AB97] Yves Andre´ and Francesco Baldassarri, Geometric theory of G-functions, Arithmetic geometry (Cortona, 1994), Sympos. Math., vol. XXXVII, Cambridge Univ. Press, Cambridge, 1997, pp. 1–22. 192

[Ada87] Colin C. Adams, The noncompact hyperbolic 3-manifold of minimal volume, Proc. Amer. Math. Soc. 100 (1987), no. 4, 601–606. 4 [Ami75] Yvette Amice, Les nombres p-adiques, Collection SUP: “Le Math´ematicien”, vol. 14, Presses Universitaires de France, Paris, 1975, Pre´face de Ch. Pisot. 7, 193 [And89] Yves Andre´, G-Functions and Geometry, Aspects of Mathematics, no. E13, Friedr. Vieweg Sohn, Braunschweig, 1989. 7, 12, 17, 37, 52, 53, 189, 190, 199 [And96] , G-fonctions et transcendance, J. Reine Angew. Math. 476 (1996), 95–125. 12

- [And00a] , S´eries Gevrey de type arithm´etique. I. The´or`emes de puret´e et de dualite´, Ann. of Math. (2) 151 (2000), no. 2, 705–740. 193, 194, 196

- [And00b] , Se´ries Gevrey de type arithm´etique. II. Transcendance sans transcendance, Ann. of Math. (2) 151 (2000), no. 2, 741–756. 193, 194, 195, 196


[And04] , Sur la conjecture des p-courbures de Grothendieck–Katz et un proble`me de Dwork, Geometric Aspects of Dwork Theory, vol. I, de Gruyter, Berlin, 2004, pp. 55–

112. 7, 12, 52

[Ang1919] Aurel Angelesco, Sur deux extensions des fractions continues alg´ebriques, Comptes Rendues Hebdomadaires des S´eances de l’Acade´mie des Sciences 18 (1919), 262–263. 51

[Ape79] Roger Apery, Irrationalite´ de ζ2 et ζ3, Aste´risque (1979), no. 61, 11–13, Luminy Conference on Arithmetic. 3, 18

- [AR79] Krishna Alladi and Michael L. Robinson, On certain irrational values of the logarithm, Number theory, Carbondale 1979 (Proc. Southern Illinois Conf., Southern Illinois Univ., Carbondale, Ill., 1979), Lecture Notes in Math., vol. 751, Springer, Berlin, 1979, pp. 1–9. 174
- [AR80] , Legendre polynomials and irrationality, J. Reine Angew. Math. 318 (1980), 137–155. 57, 174


[AZ90] Gert Almkvist and Doron Zeilberger, The method of differentiating under the integral sign, J. Symbolic Comput. 10 (1990), no. 6, 571–591. 163 [Bak64] Alan Baker, Rational approximations to √3 2 and other algebraic numbers, Quart. J. Math. Oxford Ser. (2) 15 (1964), 375–383. 56

[Bak22] , Transcendental number theory, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 2022, With an introduction by David Masser, Reprint of the 1975 original. 174

- [BB85] Daniel Bertrand and Frits Beukers, Equations´ diffe´rentielles line´aires et majorations de multiplicite´s, Ann. Sci. Ecole´ Norm. Sup. (4) 18 (1985), no. 1, 181–192. 38, 52


- [BB98] Jonathan M. Borwein and Peter B. Borwein, Pi and the AGM, Canadian Mathematical Society Series of Monographs and Advanced Texts, vol. 4, John Wiley &amp; Sons, Inc., New York, 1998, A study in analytic number theory and computational complexity, Reprint of the 1987 original, A Wiley-Interscience Publication. 30

[BBR90] Frits Beukers, Jean-Paul Be´zivin, and Philippe Robba, An alternative proof of the Lindemann-Weierstrass theorem, Amer. Math. Monthly 97 (1990), no. 3, 193–197. 193

- [BC97a] Enrico Bombieri and Paula B. Cohen, Effective Diophantine approximation on Gm. II, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 24 (1997), no. 2, 205–225. 54


[BC97b] , Siegel’s lemma, Pad´e approximations and Jacobians, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), no. 1-2, 155–178, With an appendix by Umberto Zannier, Dedicated to Ennio De Giorgi. 35, 192

[BC22] Jean-Benoˆıt Bost and Fran¸cois Charles, Projective and formal-analytic arithmetic surfaces, 2022, https://arxiv.org/abs/2206.14242v2. 10, 11, 13, 14, 15, 17, 31, 44, 45, 54, 68, 71, 89, 90, 91, 93, 97, 98, 99, 100, 107, 126, 127, 131, 134, 135, 193, 194, 199

[BCY04] Daniel Bertrand, Vladimir Chirskii, and Johan Yebbou, Effective estimates for global relations on Euler-type series, Ann. Fac. Sci. Toulouse Math. (6) 13 (2004), no. 2, 241–260. 38, 52

[Ber99] Daniel Bertrand, On Andr´e’s proof of the Siegel–Shidlovsky theorem, Colloque FrancoJaponais: Th´eorie des Nombres Transcendants (Tokyo, 1998), Sem. Math. Sci., vol. 27, Keio Univ., Yokohama, 1999, pp. 51–63. 38

[Ber12] , Le th´eor`eme de Siegel–Shidlovsky revisit´e, Number theory, analysis and geometry, Springer, New York, 2012, pp. 51–67. 38, 52 [Beu79] Frits Beukers, A note on the irrationality of ζ(2) and ζ(3), Bull. London Math. Soc.

11 (1979), no. 3, 268–272. 162

[Beu81] , Pade´-approximations in number theory, Pade´ approximation and its applications, Amsterdam 1980 (Amsterdam, 1980), Lecture Notes in Math., vol. 888, Springer, Berlin-New York, 1981, pp. 90–99. 192

[Beu84] , The values of polylogarithms, Topics in classical number theory, Vol. I, II (Budapest, 1981), Colloq. Math. Soc. J´anos Bolyai, vol. 34, North-Holland, Amsterdam, 1984, pp. 219–228. 192

[Beu87] , Irrationality proofs using modular forms, Aste´risque (1987), no. 147-148, 271–283, 345, Journ´ees arithme´tiques de Besan¸con (Besan¸con, 1985). 19, 159, 161, 162

[Beu06] , A refined version of the Siegel–Shidlovskii theorem, Ann. of Math. (2) 163

(2006), no. 1, 369–379. 193, 194, 195

[BG06] Enrico Bombieri and Walter Gubler, Heights in Diophantine Geometry, Cambridge New Mathematical Monographs, no. 4, Cambridge University Press, 2006. 7, 23, 35, 60, 75, 76, 78, 91, 182, 190

[BGMN05] Franck Barthe, Olivier Gue´don, Shahar Mendelson, and Assaf Naor, A probabilistic approach to the geometry of the lpn-ball, Ann. Probab. 33 (2005), no. 2, 480–513. 59 [BGS94] Jean-Benoıˆt Bost, Henri Gillet, and Christophe Soule´, Heights of projective varieties

and positive Green forms, J. Amer. Math. Soc. 7 (1994), no. 4, 903–1027. 4, 137 [Bin16] Gal Binyamini, Multiplicity estimates: a Morse-theoretic approach, Duke Math. J.

165 (2016), no. 1, 95–128. 53

[BLM13] Ste´phane Boucheron, G´abor Lugosi, and Pascal Massart, Concentration inequalities, Oxford University Press, Oxford, 2013, A nonasymptotic theory of independence, With a foreword by Michel Ledoux. 61

[BM80] W. Dale Brownawell and David W. Masser, Multiplicity estimates for analytic functions. II, Duke Math. J. 47 (1980), no. 2, 273–295. 53 [BM83] Enrico Bombieri and Julia Mueller, On effective measures of irrationality for r a/b and related numbers, J. Reine Angew. Math. 342 (1983), 173–196. 54

- [Bom81] Enrico Bombieri, On G-functions, Recent progress in analytic number theory, Vol. 2 (Durham, 1979), Academic Press, London-New York, 1981, pp. 1–67. 57, 189, 190, 192
- [Bom82] , On the Thue–Siegel–Dyson theorem, Acta Math. 148 (1982), 255–296. 54, 192

- [Bom83] , On Weil’s “the´or`eme de d´ecomposition”, Amer. J. Math. 105 (1983), no. 2, 295–308. 190


[Bom93] , Effective Diophantine approximation on Gm, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 20 (1993), no. 1, 61–89. 54

- [Bor1914] Emile´ Borel, Introduction g´eom´etrique a` quelques th´eories physiques, 1914. 59
- [Bos99] Jean-Benoˆıt Bost, Potential theory and Lefschetz theorems for arithmetic surfaces, Ann. Sci. Ecole´ Norm. Sup. (4) 32 (1999), no. 2, 241–312. 98, 131


[Bos01] , Algebraic leaves of algebraic foliations over number fields, Publ. Math. Inst. Hautes Etudes´ Sci. (2001), no. 93, 161–221. 44, 94, 96, 97, 132, 133, 134 [Bos04] , Germs of analytic varieties in algebraic varieties: canonical metrics and arithmetic algebraization theorems, Geometric aspects of Dwork theory. Vol. I, Walter de Gruyter, Berlin, 2004, pp. 371–418. 44, 132

[Bos20] , Theta invariants of Euclidean lattices and infinite-dimensional Hermitian vector bundles over arithmetic curves, Progress in Mathematics, vol. 334, Birkh¨auser/Springer, 2020. 13, 44, 45, 90, 94, 97, 98, 100, 105, 134, 136, 194

[Boy98] David W. Boyd, Mahler’s measure and special values of L-functions, Experiment. Math. 7 (1998), no. 1, 37–82. 31 [BR89] Jean-Paul Be´zivin and Philippe Robba, A new p-adic method for proving irrationality and transcendence results, Ann. of Math. (2) 129 (1989), no. 1, 151–160. 193, 195 [BR01] Keith Ball and Tanguy Rivoal, Irrationalite´ d’une infinit´e de valeurs de la fonction zeˆta aux entiers impairs, Invent. Math. 146 (2001), no. 1, 193–207. 5, 51

[BV89] Jean-Michel Bismut and Eric´ Vasserot, The asymptotics of the Ray–Singer analytic torsion associated with high powers of a positive line bundle, Comm. Math. Phys. 125

(1989), no. 2, 355–367. 98 [BZ19] David Broadhurst and Wadim Zudilin, A magnetic double integral, J. Aust. Math. Soc. 107 (2019), no. 1, 9–25. 198

[BZ20] Franc¸ois Brunault and Wadim Zudilin, Many variations of Mahler measures—a lasting symphony, Australian Mathematical Society Lecture Series, vol. 28, Cambridge University Press, Cambridge, 2020. 4

[BZ22] Francis Brown and Wadim Zudilin, On cellular rational approximations to ζ(5), 2022, https://arxiv.org/abs/2210.03391v2. 192 [Car54] Constantin Carathe´odory, Theory of Functions of a Complex Variable. Vol. 2, Chelsea Publishing Co., New York, 1954, Translated by F. Steinhardt. 24, 152

[Cat1882] Euge`ne Charles Catalan, Recherches sur la constante G, et sur les int´egrales eule´riennes, Me´moires de l’Acad´emie Impe´riale des Sciences de St. P´etersbourg Tome XXXI (1882), 55 p. 154

- [CC83] David V. Chudnovsky and Gregory V. Chudnovsky, Rational approximations to solutions of linear differential equations, Proc. Nat. Acad. Sci. U.S.A. 80 (1983), no. 16, 5158–5162. 38, 53, 54


- [CC85a] , Applications of Pad´e approximations to Diophantine inequalities in values of G-functions, Number theory (New York, 1983–84), Lecture Notes in Math., vol. 1135, Springer, Berlin, 1985, pp. 9–51. 52, 53, 57, 189, 190

- [CC85b] , Applications of Pad´e approximations to the Grothendieck conjecture on linear differential equations, Number theory (New York, 1983–84), Lecture Notes in Math., vol. 1135, Springer, Berlin, 1985, pp. 52–100. 37

- [CC85c] , Pad´e approximations and Diophantine geometry, Proc. Nat. Acad. Sci. U.S.A. 82 (1985), no. 8, 2212–2216. 37


[CDT21] Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, The unbounded denominators conjecture, 2021, https://arxiv.org/abs/2109.09040. 7, 8, 9, 11, 12, 13, 14, 15, 38, 40, 42, 43, 44, 60, 62, 66, 69, 70, 71, 72, 74, 77, 78, 79, 80, 81, 103, 133, 134, 196, 199

[CDT24] , Arithmetic holonomy bounds and the irrationality of the 2-adic ζ(5), 2024. 13, 67, 71, 94, 127, 192, 199, 206

[Che09] Huayi Chen, Maximal slope of tensor product of Hermitian vector bundles, J. Algebraic Geom. 18 (2009), no. 3, 575–603. 96

- [Chu79] Gregory V. Chudnovsky, Formules d’Hermite pour les approximants de Pad´e de logarithmes et de fonctions binˆomes, et mesures d’irrationalit´e, C. R. Acad. Sci. Paris S´er. A-B 288 (1979), no. 21, A965–A967. 35, 51, 56, 174, 175
- [Chu80] , Rational and Pad´e approximations to solutions of linear differential equations and the monodromy theory, Complex analysis, microlocal calculus and relativistic quantum theory (Proc. Internat. Colloq., Centre Phys., Les Houches, 1979), Lecture Notes in Phys., vol. 126, Springer, Berlin-New York, 1980, pp. 136–169. 38, 52


- [Chu83a] , Number theoretic applications of polynomials with rational coefficients defined by extremality conditions, Arithmetic and geometry, Vol. I, Progr. Math., vol. 35, Birkh¨auser Boston, Boston, MA, 1983, pp. 61–105. 51, 198, 199

- [Chu83b] , On the method of Thue–Siegel, Ann. of Math. (2) 117 (1983), no. 2, 325–382. 35, 50, 51, 56, 175


[Chu05] Wenchang Chu, Harmonic number identities and Hermite–Pad´e approximations to the logarithm function, J. Approx. Theory 137 (2005), no. 1, 42–56. 57 [Coh78] Henri Cohen, De´monstration de l’irrationalit´e de ζ(3) (d’apre`s R. Ap´ery), Se´minaire de the´orie des nombres de Grenoble 6 (1977–78), VI.1–9. 3, 18 [Coo12] Shaun Cooper, Sporadic sequences, modular forms and new series for 1/π, Ramanujan J. 29 (2012), no. 1-3, 163–183. 197

[De`b85] Pierre D`ebes, Quelques remarques sur un article de Bombieri concernant le th´eor`eme de de´composition de Weil, Amer. J. Math. 107 (1985), no. 1, 39–44. 190 [De`b86] , G-fonctions et th´eor`eme d’irreductibilit´e de Hilbert, Acta Arith. 47 (1986),

no. 4, 371–402. 37, 190 [Den50] Jacques Deny, Les potentiels d’e´nergie finie, Acta Math. 82 (1950), 107–183. 125 [DF87] Persi Diaconis and David Freedman, A dozen de Finetti-style results in search of a

theory, Ann. Inst. H. Poincare´ Probab. Statist. 23 (1987), no. 2, 397–423. 59

[DGS94] Bernard Dwork, Giovanni Gerotto, and Francis J. Sullivan, An introduction to Gfunctions, Annals of Mathematics Studies, vol. 133, Princeton University Press, Princeton, NJ, 1994. 8, 18, 52, 53, 57, 189

[DHKK22] Sinnou David, Noriko Hirata-Kohno, and Makoto Kawashima, Linear forms in polylogarithms, Ann. Sc. Norm. Super. Pisa Cl. Sci. XXIII (2022), no. 5, 1447–1490. 192

[Dir1837] Peter Gustav Lejeune Dirichlet, Beweis des Satzes, dass jede unbegrenzte arithmetische Progression, deren erstes Glied und Differenz ganze Zahlen ohne gemeinschaftlichen Factor sind, unendlich viele Primzahlen entha¨lt, 1837. 3

[dlVP49] Charles-Jean de la Valle´e-Poussin, Le potentiel logarithmique — balayage et repr´esentation conforme, 1949. 126 [DT97] Michael Drmota and Robert F. Tichy, Sequences, discrepancies and applications, Lecture Notes in Mathematics, vol. 1651, Springer-Verlag, Berlin, 1997. 60 [DV01] Lucia Di Vizio, Sur la th´eorie g´eom´etrique des G-fonctions. Le th´eor`eme de Chudnovsky a` plusieurs variables, Math. Ann. 319 (2001), no. 1, 181–213. 52, 189, 192 [Dwo99] Bernard M. Dwork, On the size of differential modules, Duke Math. J. 96 (1999), no. 2, 225–239. [Dys47] Freeman John Dyson, The approximation to algebraic numbers by rationals, Acta Math. 79 (1947), 225–240. 192 [DZ14] Simon Dauguet and Wadim Zudilin, On simultaneous diophantine approximations to ζ(2) and ζ(3), J. Number Theory 145 (2014), 362–387. 85 [Ell06] Richard S. Ellis, Entropy, large deviations, and statistical mechanics, Classics in

Mathematics, Springer-Verlag, Berlin, 2006, Reprint of the 1985 original. 61, 94 [Eul1735] Leonhard Euler, De summis serierum reciprocarum, 1735. 3 [Fis04] Ste´phane Fischler, Irrationalite´ de valeurs de zˆeta (d’apr`es Ap´ery, Rivoal, . . . ),

Aste´risque (2004), no. 294, vii, 27–62. 51 [FPLL11a] Ulises Fidalgo Prieto and Guillermo Tom´as L´opez-Lagomasino, Nikishin systems are perfect, Constructive Approximation 34 (2011), no. 3, 297–356. 51 [FPLL11b] , Nikishin systems are perfect. The case of unbounded and touching supports, J. Approx. Theory 163 (2011), no. 6, 779–811. 51

[FR03] St´ephane Fischler and Tanguy Rivoal, Approximants de Pade´ et s´eries hyperg´eom´etriques e´quilibr´ees, J. Math. Pures Appl. (9) 82 (2003), no. 10, 1369–1394. 51, 192

- [FR17] , On the denominators of the Taylor coefficients of G-functions, Kyushu J. Math. 71 (2017), no. 2, 287–298. 12, 189

- [FR18] , Rational approximation to values of G-functions, and their expansions in integer bases, Manuscripta Math. 155 (2018), no. 3-4, 579–595. 190


[FR21] , Linear independence of values of G-functions, II: outside the disk of convergence, Ann. Math. Que´. 45 (2021), no. 1, 53–93. 195 [Fug60] Bent Fuglede, The logarithmic potential in higher dimensions, Mat.-Fys. Medd. Danske Vid. Selsk. 33 (1960), no. 1, 14. 125, 126 [FW94] Gerd Faltings and Gisbert Wu¨stholz, Diophantine approximations on projective spaces, Invent. Math. 116 (1994), no. 1-3, 109–138. 60 [FW08] Peter J. Forrester and S. Ole Warnaar, The importance of the Selberg integral, Bull. Amer. Math. Soc. (N.S.) 45 (2008), no. 4, 489–534. 198, 199

- [Gal74] Alexander Ivanovich Galoˇckin, Lower bounds of polynomials in the values of a certain class of analytic functions, Mat. Sb. (N.S.) 95(137) (1974), 396–417, 471. 189, 191
- [Gal75] , Lower bounds of linear forms of the values of certain G-functions, Mat. Zametki 18 (1975), no. 4, 541–552. 191


[Gal96] , Lower bounds for linear forms of values of G-functions, Vestnik Moskov. Univ. Ser. I Mat. Mekh. (1996), no. 3, 23–29, 91, in Russian. 191

[Gol69] Gennady Mikhailovich Goluzin, Geometric Theory of Functions of a Complex Variable, Translations of Mathematical Monographs, Vol. 26, American Mathematical Society, Providence, R.I., 1969. 210

[Gro07] Misha Gromov, Metric structures for Riemannian and non-Riemannian spaces, English ed., Modern Birkha¨user Classics, Birkh¨auser Boston, Inc., Boston, MA, 2007, Based on the 1981 French original, With appendices by M. Katz, P. Pansu and S. Semmes, Translated from the French by Sean Michael Bates. 59

[GS92] Henri Gillet and Christophe Soule´, An arithmetic Riemann-Roch theorem, Invent. Math. 110 (1992), no. 3, 473–543. 98 [Had1899] Jacques Hadamard, The´or`eme sur les s´eries enti`eres, Acta Math. 22 (1899), no. 1, 55–63. 176, 178 [Hat93] Masayoshi Hata, Rational approximations to the dilogarithm, Trans. Amer. Math. Soc. 336 (1993), no. 1, 363–387. 25 [Hat98] , The irrationality of log(1 + 1/q) log(1 − 1/q), Trans. Amer. Math. Soc. 350

(1998), no. 6, 2311–2327. 191, 193 [Her1874] Charles Hermite, Sur la fonction exponentielle, 1874. 4, 35, 50, 55 [Her1893] , Sur la g´en´eralisation des fractions continues alg´ebriques, Annali di Matem-

atica, 2e s´erie, XXI (1893), 289–308, Extrait d’une lettre a` M. Pincherle. 35, 50 [Her1917] , Oeuvres, 1917. [Hil62] Einar Hille, Analytic function theory. Vol. II, Introductions to Higher Mathematics,

Ginn and Company, Boston, Mass.-New York-Toronto, 1962. 125 [Hoe63] Wassily Hoeffding, Probability inequalities for sums of bounded random variables, J. Amer. Statist. Assoc. 58 (1963), 13–30. 61

[HPHP11] Khodabakhsh Hessami Pilehrood and Tatiana Hessami Pilehrood, Bivariate identities for values of the Hurwitz zeta function and supercongruences, Electron. J. Combin. 18 (2011), no. 2, Paper 35, 30. 3

[Jac1859] Carl Gustav Jacob Jacobi, Untersuchungen ¨uber die Differentialgleichung der hypergeometrischen Reihe, J. Reine Angew. Math. 56 (1859), 149–165. 55, 57 [Jag64] Hendrik Jager, A multidimensional generalization of the Pad´e table. I–VI, Indag.

Math. 26 (1964), 193–249, Nederl. Akad. Wetensch. Proc. Ser. A 67. 51, 57 [Kat72] Nicholas M. Katz, Algebraic solutions of differential equations (p-curvature and the Hodge filtration), Invent. Math. 18 (1972), 1–118. 12 [Kol59] Ellis R. Kolchin, Rational approximation to solutions of algebraic differential equations, Proc. Amer. Math. Soc. 10 (1959), 238–244. 38, 51 [KZ01] Maxim Kontsevich and Don Zagier, Periods, Mathematics unlimited—2001 and beyond, Springer, Berlin, 2001, pp. 771–808. 3, 161

[Lan66] Serge Lang, Introduction to transcendental numbers, Addison-Wesley Publishing Co., Reading, Mass.-London-Don Mills, Ont., 1966. 51

[Lan72] Naum S. Landkof, Foundations of modern potential theory, Die Grundlehren der mathematischen Wissenschaften, vol. Band 180, Springer-Verlag, New York-Heidelberg, 1972, Translated from the Russian by A. P. Doohovskoy. 125

[Led01] Michel Ledoux, The concentration of measure phenomenon, Mathematical Surveys and Monographs, vol. 89, American Mathematical Society, Providence, RI, 2001. 59, 61

[Leg1794] Adrien-Marie Legendre, Ele´ments de G´eom´etrie, 1794. 4 [Lin1882] Ferdinand von Lindemann, Uber¨ die Zahl π, Math. Ann. 20 (1882), no. 2, 213–225.

3, 4

[Lys18] Vladimir Genrikhovich Lysov, On Diophantine approximants for the product of logarithms, 2018, https://keldysh.ru/papers/2018/prep2018_158.pdf (in Russian), pp. 1–20. 191

[Mah53] Kurt Mahler, On the approximation of π, Indag. Math. 15 (1953), 30–42, Nederl. Akad. Wetensch. Proc. Ser. A 56. 51 [Mah68] , Perfect systems, Compositio Math. 19 (1968), 95–166. 50

- [Mah76] , Lectures on transcendental numbers, Lecture Notes in Mathematics, vol. Vol. 546, Springer-Verlag, Berlin-New York, 1976. 51

- [Mah19a] , Ein Beweis der Transzendenz der P-adischen Exponentialfunktion, Doc. Math. (2019), 325–331, Reprint of the original 1933 paper. 21

- [Mah19b] , On the approximation of logarithms of algebraic numbers, Doc. Math. (2019), 527–555, Reprint of the original 1953 paper. 51


[Mai1906] Edmond´ Maillet, Introduction a` la the´orie des nombres transcendants et des proprie´t´es arithm´etiques des fonctions, 1906. 51

- [Mai27] Wilhelm Maier, Potenzreihen irrationalen Grenzwertes, J. Reine Angew. Math. 156


(1927), 93–148. 25 [Mas16] David W. Masser, Auxiliary polynomials in number theory, Cambridge Tracts in Mathematics, vol. 207, Cambridge University Press, Cambridge, 2016. 57, 182 [Mat97] Lutz Mattner, Strict definiteness of integrals via complete monotonicity of derivatives, Trans. Amer. Math. Soc. 349 (1997), no. 8, 3321–3342. 126 [Mil82] John Milnor, Hyperbolic geometry: the first 150 years, Bull. Amer. Math. Soc. (N.S.)

6 (1982), no. 1, 9–24. 4

[Mil83] , On polylogarithms, Hurwitz zeta functions, and the Kubert identities, Enseign. Math. (2) 29 (1983), no. 3-4, 281–322. 4 [Mil92] Vitali Milman, Dvoretzky’s theorem—thirty years later, Geom. Funct. Anal. 2 (1992), no. 4, 455–479. 59

[MS86] Vitali Milman and Gideon Schechtman, Asymptotic theory of finite-dimensional normed spaces, Lecture Notes in Mathematics, vol. 1200, Springer-Verlag, Berlin, 1986, With an appendix by M. Gromov. 59

[Nag97] Makoto Nagata, Regular singularities in G-function theory, Analytic number theory (Kyoto, 1996), London Math. Soc. Lecture Note Ser., vol. 247, Cambridge Univ. Press, Cambridge, 1997, pp. 321–336. 192

[Nai82] Mohan Nair, A new method in elementary prime number theory, J. London Math. Soc. (2) 25 (1982), no. 3, 385–391. 199

[Nes88] Yuri V. Nesterenko, Estimates for the number of zeros of certain functions, New advances in transcendence theory (Durham, 1986), Cambridge Univ. Press, Cambridge, 1988, pp. 263–269. 53

[Nes96] , Modular functions and transcendence questions, Mat. Sb. 187 (1996), no. 9, 65–96. 53 [Nes08] , Algebraic independence of p-adic numbers, Izv. Ross. Akad. Nauk Ser. Mat.

72 (2008), no. 3, 159–174. 21

[Nes16] , On Catalan’s constant, Trudy Mat. Inst. Steklova 292 (2016), no. Algebra, Geometriya i Teoriya Chisel, 159–176. 154, 163 [Nes19] , Mahler and transcendence: Effective constructions in transcendental number theory, Doc. Math. (2019), 123–148. 21 [Nev70] Rolf Nevanlinna, Analytic Functions, Die Grundlehren der mathematischen Wissenschaften, Springer-Verlag, New York-Berlin, 1970. 91, 210

[Nie1909] Niels Nielsen, Der eulersche dilogarithmus und seine verallgemeinerungen: Eine monographie, Nova Acta Leop. 90 (1909), 121–212. 155 [Nik80] Evgeny Mikhailovich Nikisˇin, Simultaneous Pad´e approximants, Mat. Sb. (N.S.)

113(155) (1980), no. 4(12), 499–519, 637. 51

[NP01] Yuri V. Nesterenko and Patrice Philippon (eds.), Introduction to algebraic independence theory, Lecture Notes in Mathematics, vol. 1752, Springer-Verlag, Berlin, 2001, With contributions from F. Amoroso, D. Bertrand, W. D. Brownawell, G. Diaz, M. Laurent, Yuri V. Nesterenko, K. Nishioka, Patrice Philippon, G. Re´mond, D. Roy and M. Waldschmidt. 53

[NS91] Evgeny Mikhailovich Nikiˇsin and Vladimir Nikolaevich Sorokin, Rational approximations and orthogonality, Translations of Mathematical Monographs, vol. 92, American Mathematical Society, Providence, RI, 1991, Translated from the Russian by Ralph P. Boas. 51, 125

[Osg85] Charles F. Osgood, Sometimes effective Thue–Siegel-Roth–Schmidt–Nevanlinna bounds, or better, J. Number Theory 21 (1985), no. 3, 347–389. 38, 53 [Phi91] Patrice Philippon, Sur des hauteurs alternatives. I, Math. Ann. 289 (1991), no. 2, 255–283. 4 [P´ol1923] George P´olya, Sur les se´ries enti`eres a coefficients enti`ers, Proc. London Math. Soc.

(2) 21 (1923), 22–38. 7, 68 [P´ol28] , Uber¨ gewisse notwendige Determinantenkriterien f¨ur die Fortsetzbarkeit einer Potenzreihe, Math. Ann. 99 (1928), no. 1, 687–706. 8 [Pom69] Christian Pommerenke, Hankel determinants and meromorphic functions, Mathematika 16 (1969), 158–166. 8

[PR21] Marc Pre´vost and Tanguy Rivoal, Diagonal convergence of the remainder Pade´ approximants for the Hurwitz zeta function, J. Number Theory 222 (2021), 346–361. 192

[Pre´96] Marc Pr´evost, A new proof of the irrationality of ζ(2) and ζ(3) using Pad´e approximants, J. Comput. Appl. Math. 67 (1996), no. 2, 219–235. 192

[PS98] A. N. Parshin and I. R. Shafarevich, Number theory. IV, Encyclopaedia of Mathematical Sciences, vol. 44, Springer-Verlag, Berlin, 1998, Transcendental Numbers, by Naum I. Fel’dman and Yuri V. Nesterenko, A translation of Number theory. 4 (Russian), Ross. Akad. Nauk, Vseross. Inst. Nauchn. i Tekhn. Inform., Moscow, Translation by N. Koblitz. 57, 190

[PZ84] Alberto Perelli and Umberto Zannier, On recurrent mod p sequences, J. Reine Angew. Math. 348 (1984), 135–146. 13, 17, 37, 44, 206, 209 [Rie38] Marcel Riesz, Inte´grales de Riemann–Liouville et potentiels, Acta sci. math. Szeged

9 (1938), 1–42. 125, 126

[Riv00] Tanguy Rivoal, La fonction zˆeta de Riemann prend une infinit´e de valeurs irrationnelles aux entiers impairs, C. R. Acad. Sci. Paris Se´r. I Math. 331 (2000), no. 4, 267–270. 5, 51

[Riv06] , Nombres d’Euler, approximants de Pad´e et constante de Catalan, Ramanujan

J. 11 (2006), no. 2, 199–214. 163 [Riv19] , Les E-fonctions et G-fonctions de Siegel, 2019, p. 77. 190 [Rob68] Raphael M. Robinson, An extension of Po´lya’s theorem on power series with integer

coefficients, Trans. Amer. Math. Soc. 130 (1968), 532–543. 68, 196 [Rot55] Klaus F. Roth, Rational approximations to algebraic numbers, Mathematika 2 (1955), 1–20; corrigendum, 168. 39 [Roy90] Ranjan Roy, The discovery of the series formula for π by Leibniz, Gregory and Nilakantha, Math. Mag. 63 (1990), no. 5, 291–306. 3

[RR91] Svetlozar Rachev and Ludgar Ru¨schendorf, Approximate independence of distributions on spheres and their stability properties, Ann. Probab. 19 (1991), no. 3, 1311–

1337. 59 [RT86] Georges Rhin and Philippe Toffin, Approximants de Pad´e simultan´es de logarithmes, J. Number Theory 24 (1986), no. 3, 284–297. 192 [RV96] Georges Rhin and Carlo Viola, On a permutation group related to ζ(2), Acta Arith.

77 (1996), no. 1, 23–56. 85

[RV05] , The permutation group method for the dilogarithm, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005), no. 3, 389–437. 25

[RV19] , Linear independence of 1, Li1 and Li2, Mosc. J. Comb. Number Theory 8

(2019), no. 1, 81–96. 25 [Sal07] Vladislav Kh. Salikhov, On the irrationality measure of ln 3, Dokl. Akad. Nauk 417

(2007), no. 6, 753–755. 29 [SB85] Jan Stienstra and Frits Beukers, On the Picard–Fuchs equation and the formal Brauer group of certain elliptic K3-surfaces, Math. Ann. 271 (1985), no. 2, 269–304. 159 [Sch36] Theodor Schneider, Uber¨ die Approximation algebraischer Zahlen, J. Reine Angew. Math. 175 (1936), 182–192. 39

[Sch66] Laurent Schwartz, The´orie des distributions, Publications de l’Institut de Math´ematique de l’Universit´e de Strasbourg, vol. IX-X, Hermann, Paris, 1966, Nouvelle e´dition, entie´rement corrige´e, refondue et augmente´e. 125

[Shi59] Andrei Borisovich Shidlovskii, A criterion for algebraic independence of the values of a class of entire functions, Izv. Akad. Nauk SSSR Ser. Mat. 23 (1959), 35–66. 38, 46, 51

[Shi89] , Transcendental numbers, De Gruyter Studies in Mathematics, vol. 12, Walter de Gruyter &amp; Co., Berlin, 1989, Translated from the Russian by Neal Koblitz, With a foreword by W. Dale Brownawell. 38, 51

[Sie1921] Carl Ludwig Siegel, Approximation algebraischer Zahlen, Math. Z. 10 (1921), no. 3-4,

173–213. 39 [Sie37] , Die Gleichung axn–byn = c, Math. Ann. 114 (1937), no. 1, 57–68. 56, 57 [Sie49] , Transcendental Numbers, Annals of Mathematics Studies, vol. No. 16, Prince-

ton University Press, Princeton, NJ, 1949. 52 [Sor96] Vladimir Nikolaevich Sorokin, On the measure of transcendency of the number π2,

Mat. Sb. 187 (1996), no. 12, 87–120. 51 [Sor16] , On Salikhov’s integral, Trans. Moscow Math. Soc. (2016), 107–126. 29, 85 [Sta23] In Pascal’s triangle without the 1s, what is the sum of squares of reciprocals?, Mathe-

matics Stack Exchange, 2023, https://math.stackexchange.com/q/4828596 (version: 2023-12-17). 3

[Sto74] Kenneth Stolarsky, Algebraic numbers and Diophantine approximation, Pure and Applied Mathematics, vol. No. 26, Marcel Dekker, Inc., New York, 1974. 60 [SZ90] Gideon Schechtman and Joel Zinn, On the volume of the intersection of two Lnp balls,

Proc. Amer. Math. Soc. 110 (1990), no. 1, 217–224. 59 [Thu77] Axel Thue, Selected mathematical papers of Axel Thue, Universitetsforlaget, Oslo– Bergen–Tromsø, 1977, with an introduction by Carl Ludwig Siegel. 35, 56, 57 [Thu82] William P. Thurston, Three-dimensional manifolds, Kleinian groups and hyperbolic geometry, Bull. Amer. Math. Soc. (N.S.) 6 (1982), no. 3, 357–381. 4

[Thu97] , Three-dimensional geometry and topology. Vol. 1, Princeton Mathematical Series, vol. 35, Princeton University Press, Princeton, NJ, 1997, Edited by Silvio Levy. 4

[vdP80] Alfred van der Poorten, Some wonderful formulae . . . footnotes to Ap´ery’s proof of the irrationality of ζ(3), Se´minaire Delange-Pisot-Poitou, 20e anne´e: 1978/1979. The´orie des nombres, Fasc. 2 (French), Secr´etariat Math., Paris, 1980, pp. Exp. No. 29, 7. 174

[vdP79] , A proof that Euler missed. . .Ape´ry’s proof of the irrationality of ζ(3), Math. Intelligencer 1 (1978/79), no. 4, 195–203, An informal report. 3, 5, 18, 174 [Vio04] Carlo Viola, The arithmetic of Euler’s integrals, Riv. Mat. Univ. Parma (7) 3* (2004), 119–149. 85 [Wan04] Julie Tzu-Yueh Wang, An effective Schmidt’s subspace theorem over function fields, Math. Z. 246 (2004), no. 4, 811–844. 38, 54

[Wei1885] Karl Weierstrass, Zu Lindemann’s Abhandlung: ‘Uber¨ die Ludolph’sche Zahl”., Sitzungsberichte der K¨oniglich Preussischen Akademie der Wissen-schaften zu Berlin 5 (1885), no. 2, 1067–1085. 3, 4

[Wei77] Andre´ Weil, Remarks on Hecke’s lemma and its use, Algebraic number theory (Kyoto Internat. Sympos., Res. Inst. Math. Sci., Univ. Kyoto, Kyoto, 1976), Japan Soc. Promotion Sci., Tokyo, 1977, pp. 267–274. 161

[Wir71] Eduard Wirsing, On approximations of algebraic numbers by algebraic numbers of bounded degree, 1969 Number Theory Institute (Proc. Sympos. Pure Math., Vol. XX,

State Univ. New York, Stony Brook, N.Y., 1969), Proc. Sympos. Pure Math., vol. Vol. XX, Amer. Math. Soc., Providence, RI, 1971, pp. 213–247. 39, 60, 61

[Zag09] Don Zagier, Integral solutions of Ape´ry-like recurrence equations, Groups and symmetries, CRM Proc. Lecture Notes, vol. 47, Amer. Math. Soc., Providence, RI, 2009, pp. 349–366. 1, 6, 10, 18, 159, 161, 162, 163, 164, 199

[Zan09] Umberto Zannier, Lecture notes on Diophantine analysis, Appunti. Scuola Normale Superiore di Pisa (Nuova Serie) [Lecture Notes. Scuola Normale Superiore di Pisa (New Series)], vol. 8, Edizioni della Normale, Pisa, 2009, With an appendix by Francesco Amoroso. 57

[Zan14] Umberto Zannier (ed.), On some applications of Diophantine approximations, Quaderni/Monographs, vol. 2, Edizioni della Normale, Pisa, 2014, A translation of Carl Ludwig Siegel’s “Uber¨ einige Anwendungen diophantischer Approximationen” by Clemens Fuchs, With a commentary and the article “Integral points on curves: Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier. 8, 25, 52, 55, 182, 189

[Zha95] Shouwu Zhang, Positive line bundles on arithmetic varieties, J. Amer. Math. Soc. 8

(1995), no. 1, 187–221. 98, 131 [Zud01] Wadim Zudilin, One of the numbers ζ(5), ζ(7), ζ(9), ζ(11) is irrational, Uspekhi Mat. Nauk 56 (2001), no. 4(340), 149–150. 5 [Zud03] , An Ape´ry-like difference equation for Catalan’s constant, Electron. J. Combin. 10 (2003), Research Paper 14, 10. 163 [Zud14] , Two hypergeometric tales and a new irrationality measure of ζ(2), Ann. Math. Que´. 38 (2014), no. 1, 101–117. 85, 192 [Zud17] , A determinantal approach to irrationality, Constr. Approx. 45 (2017), no. 2,

301–310. 8, 23, 28, 163 Email address: fcale@math.uchicago.edu The University of Chicago, 5734 S University Ave, Chicago, IL 60637, USA Email address: dimitrov@caltech.edu Department of Mathematics, California Institute of Technology, Pasadena, CA

91125, USA Email address: yungqing.tang@berkeley.edu Department of Mathematics, University of California, Berkeley, Evans Hall, Berke-

ley, CA 94720, USA

