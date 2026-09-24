Canad. J. Math. Vol.**53** (5), 2001 pp. 897–922

# On Some Exponential Equations of S. S. Pillai

## Michael A. Bennett

*Abstract.* In this paper, we establish a number of theorems on the classic Diophantine equation of

S. S. Pillai, *ax*− *by*= *c*,where*a*, *b* and *c* are given nonzero integers with *a*, *b* ≥ 2. In particular, we obtain the sharp result that there are at most two solutions in positive integers *x* and *y* and deduce a variety of explicit conditions under which there exists at most a single such solution. These improve or generalize prior work of Le, Leveque, Pillai, Scott and Terai. The main tools used include lower bounds for linear forms in the logarithms of (two) algebraic numbers and various elementary arguments.
## 1 Introduction

In a series of papers in the 1930’s and 1940’s, S. S. Pillai [Pi1], [Pi2], [Pi3], [Pi4] studied the Diophantine equation

(1.1) *a* *x* − *b* *y* = *c*

in positive integers*a*, *b*, *x*and *y*,where*c* is a fixed nonzero integer. Indeed, his famous conjecture that, for each such *c*, equation (1.1) has at most finitely many solutions in integers*a*, *b*, *x* and *y* exceeding unity appears for the first time in [Pi2]. This remains an outstanding open problem, though the case *c* = 1 (Catalan’s Conjecture) was essentially solved by Tijdeman [Ti] (see Mignotte [Mi2] for an excellent survey of recent developments on this front). In this paper, we will address the rather more modest problem of equation (1.1) when all three of *a*, *b* and *c* are fixed nonzero integers with *a*, *b* ≥ 2 (this is, in fact, the situation considered by Pillai in [Pi1] and [Pi2]). Here, we can relax the conditions on *x* and *y* to include the potential solutions *x* = 1or*y* = 1. Already in this case, from work of Polya [Po], it was known that equation (1.1) could possess at most finitely many integral solutions. This result was subsequently quantified by Herschfeld [He] (applying arguments of Pillai [Pi1]) who demonstrated that at most nine pairs of positive (*x*, *y*) may satisfy (1.1), provided *c* is sufficiently large relative to *a* and *b* and gcd(*a*, *b*) = 1. Subsequently, Pillai [Pi2] showed that this equation has, again if *c* is sufficiently large and gcd(*a*, *b*) = 1, at most one such solution. His proof of this result relies upon Siegel’s sharpening of Thue’s theorem on rational approximation to algebraic numbers and is hence ineffective (in the sense that, *a* *priori*, there is no way to quantify the term “sufficiently large”). With a modicum of computation, we can, in fact, find a number of examples where there are two

Received by the editors October 5, 2000; revised February 12, 2001. Supported in part by NSF Grant DMS-9700837. AMS subject classification: Primary: 11D61, 11D45; secondary: 11J86. ©c Canadian Mathematical Society 2001.

solutions to (1.1) in positive integers *x* and *y*, corresponding to the following set of equations:

2 3

|3−2=3|− 2 = 1|
|---|---|
|2 −3=2|− 3 = 5|
|2 −3=2|− 3 = 13|
|2 −5=2|− 5 = 3|
|13 − 3 = 13|− 3 = 10|
|91 − 2 = 91|− 2 = 89|
|6−2=6|− 2 = 4|
|15 − 6 = 15|− 6 = 9|
|280 − 5 = 280|− 5 = 275|
|4930 − 30 = 4930|− 30 = 4900|
|6 − 3 = 6|− 3 = 1215.|

3 5 3

4 8 5

3 7 3

3 7

(1.2) 2 13

2 5

2 3

2 7

2 5

4 4 5 8

There exist no examples of triples (*a*, *b*, *c*) for which equation (1.1) has three pos- itive solutions; this is the content of our first result:

***Theorem 1.1** If a, b and c are nonzero integers with a*, *b* ≥ 2*, then equation (1.1) has* *at most two solutions in positive integers x and y.*

This theorem sharpens work of Le ([Le, Theorem 2]; see also Shorey [Sh]) who obtained a similar result under the hypotheses min{*a*, *b*}≥10 5 ,min{*x*, *y*}≥2and gcd(*a*, *b*) = 1(incasegcd(*a*, *b*) > 1, a like result is claimed in [Le], but no proof is provided). We note that the condition min{*x*, *y*}≥2isactuallyveryrestrictive(as is evident from the examples in (1.2)) and appears crucially in the arguments of [Le]. While Theorem 1.1 is essentially sharp, as indicated by (1.2), one might, in light of Pillai’s work, believe that something rather stronger is true. We formulate this in the following:

***Conjecture 1.2*** If *a*, *b* and *c* are positive integers with *a*, *b* ≥ 2, then equation (1.1) has at most one solution in positive integers *x* and *y*, except for those triples (*a*, *b*, *c*) corresponding to (1.2).

As evidence for this, we provide a number of results, the first two of which indicate that Conjecture 1.2 is true if *c* is either “sufficiently large” or “sufficiently small”, with respect to *a* and *b*. The first of these is an explicit version of the aforementioned theorem of Pillai, valid additionally for pairs (*a*, *b*) which fail to be relatively prime (we note that Pillai’s treatment of this latter situation in [Pi2] is inadequate).

*On Some Exponential Equations of S. S. Pillai* 899

***Theorem 1.3** If a, b and c are positive integers with a*, *b* ≥ 2 *and*

2*a²* log *a a* *c* ≥ *b* (*or, if a is prime, c* ≥ *b*),

*then equation (1.1) has at most one solution in positive integers x and y.*

We take this opportunity to observe that the exponents above are artifices of our proof and may be somewhat reduced, via more precise application of lower bounds for linear forms in logarithms of algebraic numbers. If, instead, we suppose that *c* is suitably small, relative to *a* and *b*,elaboratingan argument of Terai [Te], we may derive a complementary result to Theorem 1.3. To state our result concisely, we require some notation. Let us define, given *a* and *b* integers exceeding unity, *a₀* to be the largest positive integral divisor of *a* satisfying gcd(*a₀*, *b*) = 1andwrite

log*a₀*∗ δ(*a*, *b*) = and δ (*a*, *b*) = max{δ(*a*, *b*), 1 − δ(*a*, *b*)}. log*a*

***Theorem 1.4** If a, b and c are positive integers with a*, *b* ≥ 2*, then equation (1.1) has* *atmostonesolutioninpositiveintegersxandywith*

*y* 1/δ ∗ (*a*,*b*) *b* ≥ 6000 *c*.

Terai [Te, Theorem 3] obtained a result of this shape, under the additional as- sumptions that (*x*, *y*) = (1, 1) is a solution of (1.1) and that gcd(*a*, *b*) = 1. His stated constant is 1697 rather than 6000, which reflects both the further constraints imposed and discrepancies between the lower bounds for linear forms in two loga- rithms used in [Te] and in the paper at hand. We note that the constant 6000 may be readily reduced by arguing somewhat more carefully. In case *c* = 1, Conjecture 1.2 is a well known theorem of Leveque [Lev] (proved, independently, by Cassels [Ca]). Terai (Theorem 4 of [Te]) considered the case *c* = 2 under the restrictive (and, as it transpires, unnecessary) condition that (*x*, *y*) = (1, 2) is a solution to (1.1). In fact, one may derive an efficient procedure for testing the validity of this conjecture for any fixed *c*, thereby generalizing Leveque’s theorem; for small values, we have:

***Theorem 1.5** If a, b and c are integers with a*, *b* ≥ 2 *and* 1 ≤ *c* ≤ 100*,thenequa-* *tion (1.1) has at most one solution in positive integers x and y, except for triples* (*a*, *b*, *c*) *satisfying*

(*a*, *b*, *c*) ∈{(3, 2, 1), (2, 3, 5), (2, 3, 13), (4, 3, 13), (16, 3, 13),

(2, 5, 3), (13, 3, 10), (91, 2, 89), (6, 2, 4), (15, 6, 9)}.

*In each of these cases, (1.1) has precisely two positive solutions.*

Finally, if we restrict our attention to prime values of *a* (where we assume that *c* is positive), we may verify Conjecture 1.2 for a number of fixed values of *a*.Thefirst result of this nature was obtained by Scott [Sc] in the case *a* = 2 (we will discuss this in more detail in Section 2). We prove:

***Theorem 1.6** If a*, *b* ≥ 2 *and c are positive integers, with a prime and b* ≡±1 (mod *a*)*, then (1.1) has at most one positive solution* (*x*, *y*) *unless*

(*a*, *b*, *c*) ∈{(3, 2, 1), (2, 3, 5), (2, 3, 13)}.

*In each of these cases, there are precisely two such solutions.*

An (almost) immediate corollary of this, which proves Conjecture 1.2 for *a* = 2 *n* +1prime(*i.e.*, for the Fermat primes; a presumably finite set), is the following:

***Corollary 1.7** If a* ∈{3, 5, 17, 257, 65537} *and b* ≥ 2*, then (1.1) has at most one* *positive solution* (*x*, *y*) *unless* (*a*, *b*, *c*) = (3, 2, 1)*,inwhichcasetherearetwosolutions* (*x*, *y*) = (1, 1) *and* (*x*, *y*) = (2, 3)*.*

It appears to be difficult to prove Conjecture 1.2 for an infinite family of values of *a* or, for that matter, for even a single fixed *b*. We note that Conjecture 1.2, in the special case where (1.1) possesses a minimal solution (*x*, *y*) = (1, 1), has been considered from a rather different viewpoint by Mignotte and Petho[MP],moti-˝ vated by computations of Fielder and Alford [FA]. Additionally, results of Mordell [Mo] and Pinter [Pin] on elliptic Diophantine equations may be recast as cases of ´ Conjecture 1.2, where we specify values of positive solutions (*x₁*, *y₁*)and(*x₂*, *y₂*)as (*x₁*, *y₁*,*x₂*, *y₂*) = (1, 1, 2, 3) and (2, 1, 3, 2), respectively. Further, (1.1) is a simple ex- ample of an *S*-unit equation. Though general bounds for the number of solutions to such equations have reached an admirable state of refinement (see *e.g.* Beukers and Schlickewei [BS]) or Shorey and Tijdeman [ShTi]), we feel there is still some merit in careful examination of a restricted situation.

## 2 Elementary Results

Before we proceed with the proofs of our Theorems, we will mention a related result due to Scott [Sc]. By applying elementary properties of integers in quadratic fields, Scott proved the following (an immediate consequence of Theorems 3 and 4 of [Sc]):

***Proposition 2.1** If b* > 1 *and c are positive integers and a is a positive rational prime,* *then equation (1.1) has at most one solution in positive integers x and y unless either* (*a*, *b*, *c*) = (3, 2, 1), (2, 3, 5), (2, 3, 13) *or* (2, 5, 3)*,ora*> 2*,* gcd(*a*, *b*)=1 *and the* *smallest t* ∈ N *such that b* *t* ≡ 1(mod*a*) *satisfies t* ≡ 1(mod2)*.Inthesesituations,* *the given equation has at most two such solutions. If equation (1.1), with the above hy-* *potheses, has distinct positive solutions* (*x₁*, *y₁*) *and*(*x₂*, *y₂*)*,theny₂*− *y₁* ≡ 1(mod2)*,* *unless* (*a*, *b*, *c*) = (3, 2, 1), (2, 3, 5), (2, 3, 13), (2, 5, 3) *or* (13, 3, 10)*.*

This result establishes Conjecture 1.2 in the case *a* = 2 and includes the pairs (*a*, *b*) = (3, 2) and (2, 3) as special cases (Conjecture 1.2 for these pairs was an old question of Pillai [Pi2], resolved via the theory of linear forms in logarithms of alge- braic numbers by Stroeker and Tijdeman [StTi]; see also Chein [Ch] and Herschfeld [He]). From Proposition 2.1, we can, in the proof of Theorem 1.1, restrict attention

to those *a* that possess at least two distinct prime factors (so that *a* ≥ 6). For The- orems 1.3, 1.4 and 1.5, we will also suppose that *a* ≥ 6, an assumption we will not justify until Section 7 (the proof of Theorem 1.6 will not rely upon any prior results). In all cases, we will henceforth assume, without loss of generality, that *a* and *b* are not perfect powers and that *c* is positive.

## 3 Proof of Theorem 1.1

In this section, we will prove that equation (1.1) has at most two positive solutions (*x*, *y*), provided *a*, *b* and *c* arepositiveintegerswith*a*, *b* ≥ 2. Let us suppose that, in fact, there are three such solutions (*xi*, *yi*) in positive integers, where

*x₁* < *x₂* < *x₃* and *y₁* < *y₂* < *y₃*.

We b e g in by n o tin g th at, f o r *i* = 1, 2, we have

### (3.1) yi+1xi− xi+1yi> 0.

To see this, observe that the function *A* *x* − *B* *x* is monotone increasing for *x* ≥ 1, provided *A* > *B* > 1, and so

*x* *i*+1*yi* *xi* *xi* +1 *x* *i*+1*yi*+1 *a* − *b* > *c* = *a* − *b*.

It follows that *yi*+1*xi*> *yixi*+1, as desired. Inequality (3.1), though extremely simple, will prove to be of crucial importance in establishing a “gap principle” for the solu- tions (*xi*, *yi*); *i.e.*, a result which guarantees that these solutions do not lie too close together.Inthecontextofequation(1.1),thisinequalityoccursfirstinworkofTerai [Te]. We first suppose that gcd(*a*, *b*) > 1. There thus exists a prime *p* dividing *a* and *b*, say with ord*pa* = α ≥ 1andord*pb* = β ≥ 1. Since

*a* *x* *i* (*a* *x* *i*+1−*xi* − 1) = *b* *y* *i* (*b* *y* *i*+1−*yi* − 1),

it follows that α*xi*= β*yi*for *i* = 1, 2, whereby

*x₁* = *x₂* = β, *y₁ y₂* α

contradicting (3.1). We will therefore assume, for the remainder of this section, that gcd(*a*, *b*) = 1. Let us write Λ*i*= *xi*log*a* − *yi*log*b*,

whereby Λ *i* *c* *e* −1= *y* *bi*

and so () *c* log |Λ*i*| < log *y* *i*. *b*

We will use this inequality to show, at least for *i* ≥ 2, that |Λ*i*| is “small”. From this, we will (eventually) derive a contradiction. Arguing crudely, since *x₃* > *x₂* > *x₁*,we have *a* *x* 3 ≥ *a* *x* 1 +2 > *a²c* and *a* *x* 2 ≥ *a* *x* 1 +1 > *ac*,

whence *a* = *a* < *a* for 2 ≤ *i* ≤ 3. *x* *ixii*−1

*byiaxi*− *c ai*−1− 1 It follows that *y* *ixi* *a* *i*−1 *y* *i* *b* < *a* < *i*−1 *b* *a* − 1 and so ( { *i*−1 }) *a c c* (3.2) log |Λ*i*| < log min *i*−1 *xi*, *y* *i* (*a* − 1)*a b*

for 2 ≤ *i* ≤ 3. Let us also note that

*y* *i*+1Λ*i*− *yi*Λ*i*+1= (*xiyi*+1− *xi*+1*yi*) log*a* ≥ log*a*,

where the inequality follows from (3.1). Since Λ*i*+1> 0, we thus have

(3.3) *x* *i*+1 > *y* *i*+1 > 1. log*b* log*a* Λ*i*

The following is the Corollary to Theorem 2 of Mignotte [Mi]; here, *h*(α) denotes the absolute logarithmic Weil height of α, defined, for an algebraic integer α,by

1 ∏ *h*(α) = log max{1, |σ(α)|}, [Q(α):Q] σ

where σ runs over the embeddings of Q(α)intoC.

### Lemma 3.1 Consider the linear form

Λ=*b₂* log α₂ − *b₁* log α₂

*where b₁ and b₂ are positive integers and* α₁*,* α₂ *are nonzero, multiplicatively indepen-* *dent algebraic numbers. Set*

### D = [Q(α₁,α₂):Q]/[R(α₁,α₂):R]

*and let* ρ*,* λ*,a₁ and a₂ be positive real numbers with* ρ ≥ 4*,* λ = log ρ*,*

*a* *i*≥ max{1,ρ| log α*i*|−log |α*i*| +2*Dh*(α*i*)} (1 ≤ *i* ≤ 2)

*and* *a₁a₂* ≥ max{20, 4λ²}.

*Further suppose h is a real number with* { ( ())} *b₁ b₂* *h* ≥ max 3.5, 1.5λ,*D* log + + log λ +1.377 +0.023, *a₂ a₁*

χ = *h*/λ *and* υ = 4χ +4+1/χ*. We may conclude, then, that*

log |Λ|≥−(*C₀* +0.06)(λ + *h*) 2 *a₁a₂*,

*where*   √ 2 () () √ 3/2 1 1  1 1 4λ 1 1 32 2(1 + χ)  *C₀* = 3 2+ + + + + 2 √. λ  2χ(χ +1) 3 9 3υ *a₁ a₂* 3υ *a₁a₂* 

We apply this lemma to |Λ₃| where, in the notation of Lemma 3.1, we have

*D* = 1,α1= *b*,α2= *a*, *b₁* = *y₃*, *b₂* = *x₃*

and, since we assume *b* ≥ 2and*a* ≥ 6, may take

*a₁* = (ρ + 1) log*b*, *a₂* = (ρ + 1) log*a*.

Choosing ρ = 4.74, it follows that *a₁a₂* ≥ max{20, 4λ²}.Let { ()} *x₃* *h* = max 9.365, log +0.788. log*b*

That this is a valid choice for *h* follows from the inequality

*x₃* > *y₃*. log*b* log*a*

We will treat the two possible choices for *h* in turn. Suppose first that () *x₃* *h* = log +0.788 log*b*

whereby we have

(3.4) *x₃* > 5308. log*b*

If *b* = 2, from Proposition 2.1, we may assume that *a* ≥ 15, while, for *b* ≥ 3, we may suppose that *a* ≥ 6. It follows that *a* 1 1 + *a* 1 2 and *a* 1 1 *a* 2 are both maximal for (*a*, *b*) = (15, 2) and hence, in Lemma 3.1, we have *C₀* < 0.615. Applying this lemma, we conclude that ( ())2 *x₃* log |Λ₃|>−22.24 log +2.345 log*a*log*b*. log*b*

Combining this with (3.2), we find, since *a* ≥ 6, that

( ())2 *x₃* < log*c* + log(36/35) +22.24 log *x₃* +2.345. log*b* log*a*log*b* log*a*log*b* log*b*

Since (*x₁*, *y₁*) is a solution to equation (1.1), it follows that *c* < *a* *x* 1and so, in con- junction with log*a*log*b* ≥ log 2 log 15, we have

( ())2 *x₃* − *x₁* < 0.01 + 22.24 log *x₃* +2.345. log*b* log*b*

### From (1.1), we obtain

(3.5) *a* *x* *i*+1−*xi* ≡ 1(mod*b* *y* *i* )and*b* *y* *i*+1−*yi* ≡ 1(mod*a* *x* *i* )

and, consequently, *a* *x* 3 −*x*2 > *b* *y* 2 > *b* *y* 1 *a* *x* 1.

It follows that *x₃* − *x₁* > *x₁* and so ( ())2 *x₃* < 0.02 + 44.48 log *x₃* +2.345, log*b* log*b*

contradicting (3.4). We therefore have that *h* = 9.365, whereby

(3.6) *x₃* < 5309. log*b*

### Since (3.2) and (3.3) yield

*x₃* > 1 > *b* > *a* − *a* > *a* *x* 2 −*x*1 − 1, *y₂ x₂ x₁*

### logb Λ₂ c c

where the last two inequalities follow from*a* *x* 2 − *a* *x* 1< *by*2< *ax*2and *ax*1> *c*,wemay thus conclude that *a* *x* 2 −*x*1 ≤ 5309.

Since *a* ≥ 6 and (via Proposition 2.1) ω(*a*) ≥ 2(*i.e.*, *a* possesses at least two distinct prime factors), we are left to consider

*x₂* − *x₁* = 16≤ *a* ≤ 5308 *x₂* − *x₁* = 26 ≤ *a* ≤ 72 (3.7) *x₂* − *x₁* = 36 ≤ *a* ≤ 15 *x₂* − *x₁* = 4 *a* = 6.

To deal with the remaining cases, we first note that, from (3.2), we have ∣ ∣ ∣ log*b x* *i* ∣ *c* (3.8) ∣ ∣ log − ∣ < ∣ *yi*. *a yiyib* log*a*

We may thus conclude that *xy* *ii* is a convergent in the simple continued fraction ex-

pansion to log log *ab* ,provided

*c* < 1 *y* *i* *byi*log*a* 2*yi* 2

*i.e.*,if
*b* log*a* > 2. *y* *i*

*cyi*

### In particular, since (3.5) yields

*b* *y* *i*+1−*yi* > *a* *x* *i* > *b* *y* *i*,

we have *y₃ y₃*−*y₂*+*y₁*12*y₃*+12+*y₁* *b* log*a* > *b* log*a* ≥ *b* log*a* > 2, *cy₃ y₃ y₃*

where the last inequality follows from *yi*+1≥ 2*yi*+1(whereby*y₃* ≥ 7) and *b* ≥ 2. Thus *xy* 33 is a convergent in the simple continued fraction expansion to log log *ab* .Onthe other hand, if *pr*/*qr*is the *r*-thsuchconvergent,then

∣ ∣ ∣ log*b p* *r* ∣ 1 ∣ − ∣ > ∣ log *a qr* ∣ (*ar*+1+2)*q²r*

where *ar*+1is the (*r* + 1)-st partial quotient to log log *ba* (see *e.g.* [Kh]). It follows, then, if *x* 3 = *p* *r* ,that *y₃ qr*

*y₃*12*y₃*+12+*y₁* *b* log*a b* (3.9) *ar*+1> −2> log*a* − 2. *cy₃ y₃*

For each 1 ≤ *x₂* − *x₁* ≤ 4andeach*a* in the ranges given in (3.7) we compute, for each *b* dividing *a* *x* 2 −*x*1 − 1, the initial terms in the infinite simple continued fraction expansion to log log *ba*. To carry out this calculation, we utilize Maple V and find, in all cases except (*a*, *b*) = (3257, 148), (4551, 25) and (5261, 526), that the denominator of the 19-th convergent to log log *ba* satisfies *q₁₉* ≥ 5309 log*a*. Since 3257 and 5261 are prime and 25 = 5 2, these cases are excluded by hypothesis. It follows from

*y₃* < *x₃* log*a* log*b*

and (3.6) that *y₃* < 5309 log*a* and so we necessarily have *xy* 33 = *qp* *rr* with 1 ≤ *r* ≤ 18.

The only *a* and *b* under consideration for which we find a partial quotient *ak*with *k* ≤ 19 and *ak*≥ 100000 are given in the following table

*ab ak* 1029 257 *a₄* = 146318 1837 204 *a₁₆* = 1859087 2105 526 *a₁₄* = 149863 (3.10) 2179 33 *a₈* = 169118 2194 731 *a₄* = 251316 3741 5 *a₁₄* = 197241 4348 621 *a₁₅* = 132488.

On the other hand, (3.9) implies, since *b* ≥ 2(and*a* ≥ 15 if *b* = 2), that *ar*+1> 100000 provided *y₃* ≥ 38. It follows that *y₃* ≤ 37 in all cases (since a much stronger result is a consequence of (3.9) for those (*a*, *b*) listed in (3.10)). Since

*y₃* > *a* *x* 2 −*x*1 − 1, log*a*

we have (*a* *x* 2 −*x*1 − 1) log*a* < 37, whereby 6 ≤ *a* ≤ 14 and *x₂* − *x₁* = 1(whence (*a*, *b*) ∈{(6, 5), (10, 3), (14, 13)}). For these three cases, we find that *qk*≥ 5309 log*a* with*k* = 12, 9 and 9, respectively and the largest partial quotient under consideration is *a₃* = 34 to log 13 log 14. Together with (3.9), this contradicts

*y₃* ≥ 2*y₂* +1≥ 4*y₁* +3≥ 7,

### completing the proof of Theorem 1.1.

## 4 Effective Pillai

One deficiency in the main theorem of Pillai [Pi2] is the ineffectivity stemming from the application of Siegel’s Theorem. In this section, we will derive an effective (in- deed, explicit) version, valid, additionally, for pairs (*a*, *b*) which fail to be relatively prime. We will have use of the following result (see Ribenboim [Ri, (C6.5), pp. 276–278] for a proof); to state it, we require some notation. If gcd(*a*, *b*) = 1, define *m*(*a*, *b*) and *n*(*a*, *b*)tobepositiveintegerssuchthat

*b* *n*(*a*,*b*) = 1+*la* *m*(*a*,*b*)

with *l* an integer, gcd(*l*, *a*) = 1, *m*(*a*, *b*) ≥ 2and*n*(*a*, *b*) minimal. That such *m*(*a*, *b*) and *n*(*a*, *b*)existfollowsfrom*e.g.* Ribenboim [Ri, (C6.5)]. We have

***Lemma 4.1** Suppose that a and b are relatively prime integers with a*, *b* ≥ 2*.If* *N*, *M* ≥ 2 *are positive integers with M* ≥ *m*(*a*, *b*) *and b* *N* ≡ 1(mod*a* *M* )*,thenNis* *divisible by n*(*a*, *b*)*a* *M*−*m*(*a*,*b*) *.*

In essence, this follows from the well known fact that, if *x* and *y* are non-zero, relatively prime integers and *n* > 1, then ( *n n* ) *x* − *y* gcd *x* − *y*, = gcd(*x* − *y*, *n*). *x* − *y*

To apply this lemma, we require an upper bound for *m*(*a*, *b*).

***Lemma 4.2** If a*, *b* ≥ 2 *are relatively prime integers, then*

2log*b* *m*(*a*, *b*) <φ(*a*), log 2

### where φ denotes Euler’s totient function.

**Proof** We follow work of Pillai [Pi2, see the erratum on p. 215]. Let us begin by writing *a* = *p* α 1 1 *p* α 2 2 ···*p* α *r* *r*,

where *p₁*,...,*pr*are distinct primes and α*i*∈ N, and choosing *t₁* ∈ N minimal such that *b* *t* 1 ≡ 1(mod*a²*).

We thu s h ave *b* *t* 1 = 1+*M₁p* β 1 1 *p* β 2 2 ···*p* β *r* *r* *a* *s* 1

where *s₁* ≥ 2, *M₁* ∈ N,gcd(*M₁*, *a*) = 1andβ*i*≤ α*i*− 1 for at least one value of 1 ≤ *i* ≤ *r*.If*r* = 1and*a* ≥ 3, it follows that

*t₁p* α1 −β1 *s₁*+1 *b*1= 1+*M₂a*

where gcd(*M₂*, *a*) = 1, and so *m*(*a*, *b*) ≤ *s₁* + 1. By the definition of *t₁*,wehave *t₁* ≤ φ(*a²*)andso,since*a* *s* 1< *bt*1,

2log*b*2log*b* *m*(*a*, *b*) <φ(*a*) +1<φ(*a*). log*a* log 2

On the other hand, if *a* = 2, then necessarily β₁ = 0andso

2log*b* *m*(*a*, *b*) = *s₁* <φ(*a*). log 2

If *r* ≥ 2, then arguing as in (C6.5) of Ribenboim [Ri, see pp. 275–276], if *k* ∈ N is minimal such that β*i*< *k*α*i*for 1 ≤ *i* ≤ *r*,wehave

*m*(*a*, *b*) ≤ *s₁* + *k* +1.

Suppose, without loss of generality, that (*k* − 1)α₁ ≤ β₁ < *k*α₁,sothat

*a* *s* 1 < (*M₁p* β 1 1 *p* β 2 2 ···*p* β *r* *r* ) −1 *b* *t* 1 < *p* − 1 ( *k*−1)α1 *b* *t* 1.

From *t₁* ≤ φ(*a²*), we have *s₁* − *k*−1)α₁ φ(*a²*) *a* < *p*1 (*b*

whereby *s₁* log*a* +(*k* − 1)α₁ log *p₁* <φ(*a²*) log*b*.

Since we assume that *r* ≥ 2, we thus have *a* ≥ 6, whence

*s₁* log 6 + (*k* − 1) log 2 <φ(*a²*) log*b*.

Using that *s₁* ≥ 2, we conclude that

2log*b* *m*(*a*, *b*) ≤ *s₁* + *k* +1<φ(*a*), log 2

as desired.

We will first prove Theorem 1.3 in the situation where δ(*a*, *b*) = 0. In this case, something stronger is true.

***Lemma 4.3** If a, b and c are positive integers with a*, *b* ≥ 2 *and* δ(*a*, *b*)=0*,then* *equation (1.1) has at most a single solution in positive integers* (*x*, *y*)*.*

**Proof** To prove this, note first that δ(*a*, *b*) = 0impliesgcd(*a*, *b*) > 1. If (1.1) has two distinct positive solutions (say (*x₁*, *y₁*)and(*x₂*, *y₂*), with *x₂* > *x₁*), then from

*a* *x* 2 − *b* *y* 2 = *a* *x* 1 − *b* *y* 1 = *c* > 0,

if *p* is a prime dividing gcd(*a*, *b*), with ord*pa* = α and ord*pb* = β,wehave

### (4.1) x₁α = y₁β

and, by (3.1), *x₂*α<*y₂*β.

It follows that

### (4.2) ordpc = x₂α.

Sincewehaveassumedthatδ(*a*, *b*) = 0, every prime dividing *a* also divides gcd(*a*, *b*) and thus *a* *x* 2divides *c* = *ax*1− *by*1,contradicting*x₂* > *x₁*.

If δ(*a*, *b*) > 0, Theorem 1.3 is a consequence of the following result.

***Proposition 4.4** If a, b and c are positive integers with a*, *b* ≥ 2 *and* δ(*a*, *b*)>0*,then* *equation (1.1) has at most a single solution in positive integers* (*x*, *y*) *with*

*m*(*a₀*, *b*)+5 *x* ≥. δ(*a*, *b*)

**Proof** The constant 5 on the right hand side of the above inequality may likely be replaced by 0, with a certain amount of effort; we will not undertake this here. Since δ(*a*, *b*) > 0, we have 2 ≤ *a₀* ≤ *a*. Let us suppose that we have two solutions to (1.1) in positive integers, say (*x₁*, *y₁*)and(*x₂*, *y₂*), with

*m*(*a₀*, *b*)+*k* *x₂* > *x₁* =, δ(*a*, *b*)

where *k* ≥ 5. From the equation

*a* *x* 1 (*a* *x* 2 −*x*1 − 1) = *b* *y* 1 (*b* *y* 2 −*y*1 − 1),

it follows that *b* *y* 2 −*y*1 ≡ 1(mod*a* *x* 0 1 )

and so Lemma 4.1 implies that *a₀* *x* 1 −*m*(*a*0,*b*) divides *y₂* − *y₁*.Thus

*m*( δ( *a* 0, *a*, *b* *b* )+ ) *k* −*m*(*a₀*,*b*) *m*(*a*,*b*) *k* 5 (4.3) *y₂* > *a₀* = (*a*/*a₀*) 0 *a* ≥ *a*.

On the other hand, *c* < *a* *x* 1 ,so () 2 *m*(*a₀*, *b*)+*k* log *a* log*c* < *x₁* log*a* =. log*a₀*

The first inequality in (4.3) thus implies that

*y₂* log*b* > (*a*/ ( *a₀*) *a* log ) *a₀* log*b* ≥ ( *a* log*b* ). *m*(*a₀*,*b*) *k k*

log*c m*(*a₀*, *b*)+*k* log² *a m*(*a₀*, *b*)+*k* log*a*

From Lemma 4.2, we have

φ(*a²*0) log*b a²*0log*b a²* log*b* *m*(*a₀*, *b*) < < ≤ log 2 log 2 log 2

and so

(4.4) *y₂* log*b* > (2 *a*

) > 73,
*k*

log*c* log 2 *a* + log *k b* log*a*

where the second inequality follows from *k* ≥ 5, *a* ≥ 6and*b* ≥ 2. We will use (4.3) and (4.4) to deduce absolute upper bounds upon *a* and *y₂*, in conjunction with Lemma 3.1. Let us write Λ₂ = *x₂* log*a* − *y₂* log*b*,

where, in the notation of Lemma 3.1, we have

*D* = 1,α1= *b*,α2= *a*, *b₁* = *y₂*, *b₂* = *x₂*, *a₁* = (ρ + 1) log*b*, *a₂* = (ρ + 1) log*a*.

Further, take ρ = 4.1and { ()} *x₂* *h* = max 9, log +0.9. log*b*

As before, these are valid choices in Lemma 3.1. Suppose first that () *x₂* *h* = log +0.9, log*b*

whereby we have

(4.5) *x₂* > 3294. log*b*

By Proposition 2.1 and our assumption that *a* ≥ 6, it follows that

1 + 1 and 1 *a₁ a₂ a₁a₂*

are both maximal for (*a*, *b*) = (6, 2) and hence, in Lemma 3.1, we have *C₀* < 0.87. Applying this lemma, we conclude that

( ())2 *x₂* log |Λ₂|>−24.2 log +2.4 log*a*log*b*. log*b*

Combining this with (3.2), we find, since *a* ≥ 6, that

( ())2 (4.6) *x₂* < log(6*c*/5) +24.2 log *x₂* +2.4. log*b* log*a*log*b* log*b*

Since *x₂* > *y₂* > 73 log(*c*), log*b* log*a* log*a*log*b*

where the latter inequality follows from (4.4), (4.6) thus implies (with *a* ≥ 6and *b* ≥ 2) that ( ())2 *x₂* < 0.2+24.6 log *x₂* +2.4 log*b* log*b*

which contradicts (4.5). We therefore have

*y₂* < *x₂* < 3295. log*a* log*b*

From inequality (4.3), it follows that

*a* < 3295. 5

log*a*

Since *a* ≥ 6, this contradiction completes the proof of Proposition 4.4.

We will now prove Theorem 1.3. As previously mentioned, the cases *a* = 3and *a* = 5 will be treated in Section 7. From Proposition 2.1, we therefore assume *a* ≥ 6. If δ(*a*, *b*) = 0, then the desired conclusion is immediate from Lemma 4.3. Let us suppose that *a*, *b* and *c* are positive integers with *a*, *b* ≥ 2, δ(*a*, *b*) > 0and*c* ≥ 2*a²* log *a* *b*, for which equation (1.1) possesses distinct positive solutions (*x₁*, *y₁*)and (*x₂*, *y₂*)(with*x₂* > *x₁*). Since *a* *x* 1> *c*,wethushave*x₁* > 2*a²* log*b*. On the other hand, Lemma 4.2 gives

*m*(*a₀*, *b*) = *m*(*a₀*, *b*) log*a* < *a* log*b*log*a* ≤ *a* log*b* 20 2

δ(*a*, *b*) log*a₀* log 2 log*a₀* log 2

and so () *m*(*a₀*, *b*) 12 *x₁* − > 2 − *a* log*b*. δ(*a*, *b*) log 2

Since *a* ≥ 6, *b* ≥ 2and*a₀* ≥ 2, this last quantity exceeds 5log log *a*0 *a*, completing the proof of Theorem 1.3, in case *a* is composite. Let us now suppose that *a* ≥ 7isprime,*b* ≥ 2and*c* ≥ *b* *a* .Sinceδ(*a*, *b*) > 0, it follows that gcd(*a*, *b*) = 1. We begin by calculating *m*(*a*, *b*) more precisely in this situation. Choose *n* to be the smallest positive integer such that *b* *n* ≡ 1(mod*a*)and write*b* *n* = 1+*ja*.Ifgcd(*j*, *a*) = 1, then

( )
*an* 2*a*2 2 3 *b* ≡ 1+*ja* + *j a* (mod *a*). 2

Since *a* > 2 is prime, it follows that *b* *an* ≡ 1+*ja²* (mod *a³*), whence ( *an* ) *b* − 1 gcd 2, *a* = 1 *a*

and therefore *m*(*a*, *b*) = 2. If, on the other hand, gcd(*j*, *a*) > 1(sothat*a* divides

*j*), then we can write *b*
*n* = 1+*la* *m*(*a*,*b*) .Since*n* divides φ(*a*) = *a* − 1and,via Proposition 2.1, we may assume that *n* is odd, we have *n* ≤ *a*− 2 1 and so

*m*(*a*,*b*) *n* *a*−1 2 *a* < *b* ≤ *b*.

It follows that {} *a* − 1 log*b* (4.7) *m*(*a*, *b*) < max 2,. 2 log*a*

Now *a* − 1 log*b* ≥ 2 2 log*a*

for *a* ≥ 7prime,unless*b* = 2and7 ≤ *a* ≤ 17 or (*a*, *b*) = (7, 3). From Proposi- tion 2.1, if (*a*, *b*) ̸ *x* 1> *c* ≥ *ba*, (4.7) implies that *x₁* > 2*m*(*a*, *b*)and thus Lemma 4.1 yields = (7, 2), since *a* *x₁*−*m*(*a*,*b*) *x* 1 +1 2 *y₂* > *a* ≥ *a*.

Applying the arguments immediately preceding and following (4.6), we obtain log *y* 2 *a* <

3295. If *a* ≥ 47, this implies that *x₁* ≤ 4, contradicting *x₁* > 2*m*(*a*, *b*) ≥ 4. Similarly, we have *x₁* ≤ 9(if*a* = 7), *x₁* ≤ 7(if11 ≤ *a* ≤ 13), *x₁* ≤ 6(if17 ≤ *a* ≤ 19) and *x₁* ≤ 5(if23 ≤ *a* ≤ 43). Since *a*
*x* 1> *c* ≥ *ba*, we derive the inequalities *b* ≤ 12 (if *a* = 7), *b* ≤ 4(if*a* = 11), *b* ≤ 3(if*a* = 13), *b* = 2(if*a* = 17 or 19) and a contradic- tionforlargervaluesof*a*. After applying Proposition 2.1, we are left to consider only the pairs (*a*, *b*) = (7, 11), (11, 3) and (13, 3). In each case, we have *m*(*a*, *b*) = 2and so the inequalities

*a* *x* 1 −*m*(*a*,*b*) < 3295 log*a*, *a* *x* 1 > *c* ≥ *b* *a* and *x₁* ≥ 2*m*(*a*, *b*)+1= 5

lead to immediate contradictions. Finally, if we suppose that (*a*, *b*) = (7, 2), then

(−1) *y* 1 ≡ (−1) *y* 2 (mod 3),

which implies that *y₁* ≡ *y₂* (mod 2), contradicting Proposition 2.1.

## 5 Generalizing Terai

In [Te], Terai obtains a result which implies Conjecture 1.2 in case equation (1.1) has the solution (*x*, *y*) = (1, 1) and (*a*, *b*, *c*) are relatively prime, positive integers with *a* ≥ 2and*b* ≥ 1697*c*. In this section, we will generalize this to include the possibility that gcd(*a*, *b*) > 1 and eliminate any suppositions about the size of the smallest solution (*x*, *y*). Suppose that *a*, *b* and *c* are positive integers, with *a*, *b* ≥ 2, for which we have two positive solutions (*x₁*, *y₁*)and(*x₂*, *y₂*) to (1.1), with *x₁* < *x₂* and

*y₂ y₁* 1/δ ∗ (*a*,*b*) *b* > *b* ≥ 6000*c*,

where δ ∗ (*a*, *b*) = max{δ(*a*, *b*), 1 − δ(*a*, *b*)}.

Let us define, as in Section 1, *a₀* and *b₀* to be the largest positive integral divisors of *a* and *b*, respectively, relatively prime to *b* and *a*, respectively. From (4.2) and the arguments preceding it, we have that (*a*/*a₀*) *x* 2divides *c* and so

*c* ≥ *a* (1−δ(*a*,*b*))*x*2.

Since

*x₁ y₁* 1/δ ∗ (*a*,*b*) (5.1) *a* > *b* > 6000*c*,

it follows that () 1 − δ(*a*, *b*) *x₁* > ∗ *x₂*. δ (*a*, *b*)

From *x₂* > *x₁* and the definition of δ ∗ (*a*, *b*), we thus have δ(*a*, *b*) > 1/2andso δ ∗ (*a*, *b*) = δ(*a*, *b*). From (4.1),

(*a*/*a₀*) *x* 1 = (*b*/*b₀*) *y* 1

*y₁ x₁ y₁ x₂*−*x₁ y₁* and so *b* > 6000*c*, *a* = *b* + *c* and *a* ≡ 1(mod*b₀*) together imply that

*x* 2 −*x*1*y*16000*x*16000δ(*a*,*b*)*x*1 *a* > *b₀* > *a₀* = *a*. 6001 6001

We may therefore conclude that

() log(6001/6000) (5.2) *x₂* > 1+δ(*a*, *b*) *x₁* −. log*a*

Since δ(*a*, *b*) > 1/2, *a* and *b* are necessarily multiplicatively independent and we may again apply Lemma 3.1 to Λ₂ = *x₂* log*a* − *y₂* log*b*,wherewetake

*D* = 1,α1= *b*,α2= *a*, *b₁* = *y₂*, *b₂* = *x₂*, *a₁* = (ρ + 1) log*b*, *a₂* = (ρ + 1) log*a*.

Choosing ρ = 4.7and { ()} *x₂* *h* = max 9.45, log +0.79. log*b*

we argue as in Section 3 (with *a* 1 1 + *a* 1 2 and *a* 1 1 *a* 2 maximal for (*a*, *b*) = (6, 2), whence *C₀* < 0.65). Our conclusion is that, if () *x₂* *h* = log +0.79, log*b*

whence

(5.3) *x₂* > 5767, log*b*

we have ( ())2 *x₂* < log(6*c*/5) +23.1 log *x₂* +2.4. log*b* log*a*log*b* log*b*

From (5.1), *c* < 6000 δ(*a*,*b*) *a* δ(*a*,*b*)*x*1

and so, combining this with (5.2) and using that δ(*a*, *b*) > 1/2, we find that

*x₂* − log(6*c*/5) > 1 *x₂*, log*b* log*a*log*b* 1+δ(*a*, *b*) log*b*

whereby ( ())2 *x₂* < 23.1 1+δ(*a*, *b*) log *x₂* +2.4. ()

log*b* log*b*

Since δ(*a*, *b*) ≤ 1, this contradicts (5.3). It follows that () *x₂* log +0.79 < 9.45, log*b*

or *x₂* < 5768. log*b*

On the other hand, (3.2) and (3.3) imply that

*x₂* > 1 > *b* > 6000, *y₁*

### logb Λ₁ c

### which yields the desired contradiction.

## 6 Small Values of c

In this section, we will prove Conjecture 1.2 for all 1 ≤ *c* ≤ 100, including cases with gcd(*a*, *b*) > 1. Our proof will, in contrast to those of Leveque [Lev] and Cassels [Ca] for *c* = 1, rely upon lower bounds for linear forms in logarithms. It does not appear to be a routine matter to extend their arguments to larger values of *c*. Suppose first that gcd(*a*, *b*) = 1 and that we have two positive solutions (*x₁*, *y₁*) and (*x₂*, *y₂*) to (1.1), with *x₁* < *x₂* and *y₁* < *y₂*. Once again, applying Lemma 3.1 to

Λ₂ = *x₂* log*a* − *y₂* log*b*,

we may choose ρ = 5.11 and { ()} *x₂* *h* = max 8.56, log +0.773. log*b*

If we have () *x₂* *h* = log +0.773, log*b*

then

(6.1) *x₂* > 2409 log*b*

and thus, since *a* 1 1 + *a* 1 2 and *a* 1 1 *a* 2 are maximal for (*a*, *b*) = (7, 2), *C₀* < 0.556. Applying Lemma 3.1, we conclude that ( ())2 *x₂* log |Λ₂|>−22.997 log +2.405 log*a*log*b*. log*b*

Combining this with (3.2), we find, since *a* ≥ 6, that

( ())2 *x₂* < log(6*c*/5) +22.997 log *x₂* +2.405. log*b* log*a*log*b* log*b*

From 1 ≤ *c* ≤ 100 and log*a*log*b* ≥ log 7 log 2, we thus have

( ())2 *x₂* < 3.715 + 22.997 log *x₂* +2.405, log*b* log*b*

contradicting (6.1). It follows that

(6.2) *b* < *x₂* < 2410. *y₁*

*c* log*b*

For each value of 1 ≤ *c* ≤ 100, this provides an upper bound upon *b* *y* 1and, via *a* *x* 1= *by*1+ *c*, upon *ax*1. To complete the proof of Theorem 1.5 for relatively prime *a* and *b*, we will argue as in Section 3. Let us first suppose that

*b* log*a* > 2, *y₂*

*cy₂*

so that *xy* 22 is a convergent in the simple continued fraction expansion to log log *ba* ,say *x* 2 = *p* *r* .Infact,wemusthave*x₂* = *pr*and *y₂* = *qr*.Ifnot,thengcd(*x₂*, *y₂*) = *d* > 1 *y₂ qr* and so, writing *x₂* = *dx* and *y₂* = *dy*,

∑ *d*−1 *a* *x* 2 − *b* *y* 2 = (*a* *x* − *b* *y* ) · *a* *ix* *b* (*d*−*i*−1)*y* = *c*. *i*=0

It follows that

∑ *d*−1 (6.3) *a* *ix* *b* (*d*−*i*−1)*y* ≤ *c*. *i*=0

If *x₁* = 1, this is an immediate contradiction, since *a* > *a* − *b* *y* 1= *c*. Similarly, if *x₁* = 2, we have *x₂* ≥ 3andso*a* (*d*−1)*x* > *a²* − *b* *y* 1. We may thus assume that *x₁* ≥ 3 (so that *x₂* ≥ 4). If *d* = 2and*x₂* = 4, we have *y₂* ≥ 6, whereby inequality (6.3) implies that *a²* + *b³* ≤ *c* ≤ 100. Since we assume that *a* and *b* are not perfect powers, with gcd(*a*, *b*) = 1, Proposition 2.1 implies (*a*, *b*) = (7, 2), contradicting 0 < *a⁴* − *b* *y* 2≤ 100. If *d* = 2and*x₂* ≥ 6, then *y₂* ≥ 4andso*a³* + *b²* ≤ 100, contradicting *a* ≥ 6. Finally, if *d* ≥ 3and*x₂* ≥ 4, then (*d*− 1)*x* ≥ 3andso*a³* < 100, again contradicting *a* ≥ 6. We thu s h ave

*b* *y* 2log*a bqr*log*a* (6.4) *ar*+1> −2= − 2. *cy₂ cqr*

For each pair (*a*, *b*) under consideration, we compute the initial terms in the contin- ued fraction expansions to log log *ba* via Maple V and check to see if there exists a conver- gent *pr*/*qr*with *pr*< 2410 log*b*, *pr*≥ 2, *qr*≥ 3 and related partial quotient *ar*+1 satisfying (6.4). This is a relatively substantial calculation, as there are roughly seven million pairs (*a*, *b*) to treat. We find that the numerators *pr*satisfy *p₁₆* > 2410 log*b*, with precisely three exceptions corresponding to (*a*, *b*) = (98, 17), (108, 53) and (165, 91). In the first of these, we have *p₁₈* > 2410 log*b*, while in the second and third, we have *p₁₇* > 2410 log*b*. The largest partial quotient we encounter, associ- ated with a convergent for which *pr*< 2410 log*b*,is*a₈* = 15741332, corresponding

to (*a*, *b*) = (1968, 1937) (this contradicts (6.4), however). In fact, the only (*a*, *b*)not excluded by Proposition 2.1 for which we find convergents and partial quotients sat-

|isfying all the desired properties have either (p|||, q|) = (2, 3) or are as given in the|
|---|---|---|---|---|
|following table:|abra||p q|c|
||23 2|4 10|2 9|15, 17, 19, 21|
||45 2|3 30|2 11|29, 37, 41, 43|
||91 2|4 31|2 13|87, 89|
||13 3|4 79|3 7|10, 88|
|(6.5)|47 3|4 54|2 7|22, 38, 44|
||421 3|4 1034|2 11|94|
||56 5|4 228|2 5|11, 31, 51|
||130 7|4 175|2 5|93|
||6 11|3 21|4 3|95|
||3 13|3 79|7 3|14, 68, 74.|

*r r*

*r r r*

Since a theorem of Mordell [Mo] ensures that the Diophantine equation

*a* − *b* = *a²* − *b³*

### has precisely the solutions

(*a*, *b*) ∈{(−14, 6), (−2, 2), (0, −1),(0, 0), (0, 1), (1, −1), (1, 0),

(1, 1), (3, 2), (15, 6)},

we may restrict attention to (*a*, *b*, *c*) in (6.5). It is easily checked that amongst these, there exist positive integers *x₁* < *pr*and *y₁* < *qr*with

*a* *p* *r* − *b* *q* *r* = *a* *x* 1 − *b* *y* 1 > 0

only for (*a*, *b*, *c*) = (91, 2, 89) and (13, 3, 10). Next suppose that

(6.6) *b* log*a* ≤ 2. *y₂*

*cy₂*

Since *a* ≥ 6, *y₂* ≥ 3and1 ≤ *c* ≤ 100, we thus have 2 ≤ *b* ≤ 7. More precisely, if *b* = 7, it follows that *y₂* = 3and*y₁* = 1, whereby *a* *x* 1divides 48. This implies that *c* ≤ 41, contradicting (6.6). Similarly, if *b* = 6, *y₂* = 3, *y₁* = 1, 35 is divisible by *a* *x* 1 and so*c* ≤ 29, again contrary to (6.6). If*b* = 5, *y₁* = 1, *y₂* = 3or4and*a* *x* 1divides 24 or 124, respectively. We thus have *a* *x* 1∈{6, 12, 24} if *y₂* = 3or*ax*1∈{31, 62, 124}, if *y₂* = 4, in each case contradicting (6.6). If *b* = 3, then Proposition 2.1 implies that we may assume *a* ≥ 10, so (6.6) and *c* ≤ 100 yield *y₂* ≤ 5, whence *a* *x* 1divides 8 (if (*y₁*, *y₂*) = (1, 3)), 26 (if (*y₁*, *y₂*) = (1, 4) or (2, 5)) or 80 (if (*y₁*, *y₂*) = (1, 5)). The first of these is excluded by Proposition 2.1, the second and third by inequality (6.6).

If *b* = 2, *a* ≥ 7andso*y₂* ≤ 10. It follows that *a* *x* 1divides 2*y*2−*y*1− 1, where 2 ≤ *y₂* − *y₁* ≤ 9. From *a* ≥ 6and

*a²* ≤ *a* *x* 2 ≤ 2 *y* 2 + 100 ≤ 1124,

whereby *a* ≤ 33, we have that *a* *x* 1isequaltooneof7(with*y₂* − *y₁* ∈{3, 6, 9}), 15 (*y₂* − *y₁* ∈{4, 8}), 17 (*y₂* − *y₁* = 8), 21 (*y₂* − *y₁* = 6) or 31 (*y₂* − *y₁* = 5). The cases *a* *x* 1= 17 and 21 immediately contradict (6.6). If *ax*1= 7 then (6.6) implies (*y₁*, *y₂*) = (1, 4) so that 7 *x* 2= 21. Similarly, *ax*1= 15 leads to 15*x*2= 45 and*ax*1= 31 implies 31 *x* 2= 93. These contradictions complete the proof of Theorem 1.5 for pairs (*a*, *b*)withgcd(*a*, *b*) = 1. Finally, we turn our attention to triples (*a*, *b*, *c*)withgcd(*a*, *b*) > 1and1 ≤ *c* ≤

100. If the equation at hand has two positive solutions, then, from
*a* *x* 1 (*a* *x* 2 −*x*1 − 1) = *b* *y* 1 (*b* *y* 2 −*y*1 − 1),

if ord*pa* = α and ord*pb* = β, equations (4.1) and (4.2) are necessarily satisfied. For fixed *c*, this yields bounds upon α and *x₂*, and hence upon *x₁*, *y₁* and β.Since

(6.7) *y₂*β ≥ *x₂*α +1,

the equation

*y₁* *x* *x* 2 *y₂* (6.8) (*b* + *c*)1− *b* = *c*

provides explicit bounds upon *b* and, via *a* *x* 1= *by*1+ *c*, upon *a*. By way of example, we will give our arguments in detail for *c* = 4, 8 and 9, noting that we need not consider squarefree values of *c*.If*c* = 4, then gcd(*a*, *b*) > 1implies gcd(*a*, *b*) = 2 and so, from (4.2), *x₂* = 2andα = 1. Equation (4.1) thus implies that *x₁* = *y₁* = β = 1 and so, from (6.7) and (6.8),

(*b* +4) 2 − *b³* ≥ 4.

This implies that *b* ≤ 3. Since 2 divides *b*, it follows that *b* = 2. We thus have 2 *y* 2= 32 and so *y₂* = 5, corresponding to 6 − 2 = 62− 25= 4. If *c* = 8, we have, if gcd(*a*, *b*) > 1, that gcd(*a*, *b*) = 2, *x₂*α = 3(sothat*x₂* = 3and α = 1) and *x₁* ∈{1, 2}. In the first case (where we have *y₁* = β = 1), we are led to

(*b* +8) 3 − *b⁴* ≥ 8,

whereby *b* ≤ 7. Since ord₂ *b* = β = 1, in this situation, we thus have *b* = 2or*b* = 6, whence 2 *y* 2= 992 or 6*y*2= 2736, both contradictions. If, instead, *x₁* = 2, then (4.1) implies that *y₁*β = 2. In case *y₁* = 1, we have, from *y₂* ≥ 2*y₁* +1,

(*b* +8) 3/2 − *b³* ≥ 8,

and so *b* ≤ 3, contradicting β = 2. If *y₁* = 2, *y₂* ≥ 5and

(*b²* +8) 3/2 − *b⁵* ≥ 8,

whence *b* ≤ 2(sothat*b* = 2). Since 12 is not a square, we conclude that equa- tion (1.1) has at most one positive solution (*x*, *y*)provided*c* = 8andgcd(*a*, *b*) > 1. Similarly, if we consider *c* = 9withgcd(*a*, *b*) > 1, then necessarily *x₁* = *y₁* = α = β = 1and*x₂* = 2, so that

(*b* +9) 2 − *b³* ≥ 9.

This implies that *b* ≤ 6. Since 3 divides *b*, we are thus left with the cases *b* = 3and *b* = 6. In the former, (6.8) yields 3 *y* 2= 135, a contradiction, while the latter leads to 6 *y* 2= 216; *i.e.*,totheknownexample15− 6 = 152− 63= 9. Arguing similarly for the remaining 36 non-squarefree values of *c* ≤ 100, we find no other additional triples (*a*, *b*, *c*) for which (1.1) has two positive solutions and gcd(*a*, *b*) > 1. This completes the proof of Theorem 1.5.

## 7PrimeValuesofa

In the previous section, we studied the problem of deducing Conjecture 1.2 for fixed values of*c*. Essentially, we used the fact that Theorem 1.4 enables one to bound*a* and *b* explicitly in terms of *c*. If instead, we suppose that *a* is fixed (where *c* is positive), we cannot usually obtain such bounds upon *c*, solely in terms of *a*.Inthespecialcase where *a* = 2, however, Conjecture 1.2 is a consequence of Proposition 2.1. We will now extend this to include all primes of the form*a* = 2 *n* +1, for*n* ∈ N. Unfortunately, this is, in all likelihood, just the set

### a ∈{3, 5, 17, 257, 65537}

(*i.e.*, the known Fermat primes). From Proposition 2.1, if *a* is prime and *s* is the smallest positive integer such that *b* *s* ≡ 1(mod*a*), then Conjecture 1.2 obtains pro- vided*s*is even. Theorem 1.6 will therefore follow from showing that a like conclusion is valid for *s* = 1. We suppose, then, that *a* ≥ 3isprimeand*b* ≡ 1(mod*a*). Fur- ther,assume,asusual,thatwehavedistinctpositivesolutions(*x₁*, *y₁*)and(*x₂*, *y₂*)to (1.1), with *x₂* > *x₁*. From Section 4, either *b* = 1+ *ja* with gcd(*j*, *a*) = 1 (whereby *n*(*a*, *b*) = *a* and *m*(*a*, *b*) = 2) or *b* = 1+*la* *m*(*a*,*b*) for some positive integer *l* with gcd(*l*, *a*) = 1. In the first case, *a* *x* 1> *by*1≥ *b* > *a* and so *x₁* ≥ 2. Lemma 4.1 thus implies that *a* *x* 1 −1 divides *y₂* − *y₁*. In the second, since *a* *x* 1> *b* > *am*(*a*,*b*),wehave *x₁* ≥ *m*(*a*, *b*)+1and*y₂* − *y₁* divisible by *a* *x* 1 −*m*(*a*,*b*). Arguing as in previous sections, we find, if *x₂* ≥ 2410 log*b*,that () ( ()) 2 (7.1) *x₂* < +22.997 log *x₂* +2.405. log *ac*/(*a* − 1) log*b* log*a*log*b* log*b*

Since *c* < *a* *x* 1, () log *ac*/(*a* − 1) log(3/2) *x₁ x₁* (7.2) < + < 0.19 +. log*a*log*b* log 3 log 7 log*b* log*b*

Let us first suppose that *b* = 1+ *ja* with gcd(*j*, *a*) = 1(sothatwemaywrite *y₂* − *y₁* = *ta* *x* 1 −1 for *t* apositiveintegerand*x₁* ≥ 2). If *x₁* = 2, then *b* ≥ 7, with (7.1) and (7.2), contradicts *x₂* ≥ 2410 log*b* and hence

(7.3) *y₂* < *x₂* < 2410 or *y₂* < 2410 log*a*. log*a* log*b*

From *b* > *a*,wehave*y₁* = 1, 1 ≤ *j* ≤ *a* − 1 and, via Proposition 2.1, may assume that *y₂* is even (so that *t* is odd). It follows that *x₂* is odd, since otherwise, writing *x₂* = 2*x* and *y₂* = 2*y*,

*a²* − *b* = *a²* *x* − *b²* *y* ≥ *a* *x* + *b* *y* > *a²*.

We may thus restrict attention to those pairs (*a*, *b*) for which the smallest positive integer *s* with *a* *s* ≡ 1(mod*b*) is odd. In particular, this enables us to suppose that 1 < *j* < *a* − 1, since *a* *s* ≡ 1(mod*a²* − *a* +1)implies*s* ≡ 0(mod6),while*a* *s* ≡ 1(mod*a* +1)implies*s* ≡ 0 (mod 2). Further, considering the equation

(7.4) *a²* − (1 + *ja*) = *a* *x* 2 − (1 + *ja*) *y* 2

modulo 3 and modulo 8 implies that *a* ̸ ≡ 2(mod3),*b* ̸ 4 ,wefindthat ≡ 2 (mod 3) and either *a* (7.5) − *j* ≡ 1(mod8)or*j* ≡− (1 +1 (mod 8). Similarly, working modulo *ta*) *tj²a* +1+*tj*≡ 0(mod*a²*). *a* 2

In particular, *a* divides 1 + *tj* and thus, since *j* < *a* − 1, it follows that *t* ≥ 3. Inequality (7.3) thus yields *ta* < 2410 log*a*,whence3≤ *a* ≤ 7121. For each prime *a* between 3 and 7121, we search, via Maple V, for integers *j* and *t* (*i.e.*, for quadruples (*a*, *b*, *c*, *y₂*)) which satisfy the above elementary constraints. We find none. We argue similarly for larger values of *x₁*, where we again deduce

(7.6) *a* *x* 1 −1 < *y₂* < 2410 log*a*,

so that 3 ≤ *x₁* ≤ 8and3≤ *a* ≤ 103. We search for quadruples (*a*, *b*, *c*, *y₂*) satisfying *b* = 1+*ja*, *y₂* = *y₁* +*ta* *x* 1 −1, *c* = *a* *x* 1− *by*1and, analogous to (7.5),

(*ta* +2*y₁* − 1) *tj a* 2 +1+*tj*≡ 0(mod*a²*). *x₁*−1

Here, *j* and *t* are integers with gcd(*j*, *a*) = 1,*t* odd and

*x* 1 − *y* *y* 1 2410 log*a* 1 ≤ *j* ≤ *a*1, 1 ≤ *t* < *x* 1 −1. *a*

For each of these quadruples, we obtain congruence conditions upon *x₂* such that *a* *x* 2= *by*2+ *c*, by considering the equation modulo *m* for *m* ∈{3, 4, 5, 7, 11, 13}.In conjunction with the fact that *x₂* ≡ *x₁* (mod *s*)where*s* is the smallest positive integer

such that *a* *s* ≡ 1(mod*b*), these conditions lead to contradictions in all cases except (*a*, *b*, *c*, *y₂*) = (79, 243321, 249718, 6242). For this quadruple (*a*, *b*, *c*, *y₂*), we have *b* *y* 2+ *c* ̸6), and hence conclude as desired. Now, let us turn our attention to those ≡ 0(mod*a b* ≡ 1(mod*a*)oftheform*b* = 1+*la* *m*(*a*,*b*), for*l* ∈ N with gcd(*l*, *a*) = 1. As mentioned previously, we may write *x₁* = *m*(*a*, *b*)+*k* and *y₂* − *y₁* = *ta* *k* ,where*k* and *t* are positive integers and *m*(*a*, *b*) < log log *ba* .Again,if *x₂* ≥ 2410 log*b*, we have (7.1) and, from (7.2), () log *ac*/(*a* − 1) *x₁* 1 *k* (7.7) < 0.19 + < 0.19 + +. log*a*log*b* log*b* log*a* log*b*

Since *y₂* > *a* *k*, *b* > *a* *m*(*a*,*b*) and log *x* 2 *b* > log *y* 2 *a* ,wefindthat

(7.8) *x₂* > *m*(*a*, *b*)*a* *k*.

Combining (7.1), (7.7) and (7.8), from *a* ≥ 3, we find that *x₂* < 2410 log*b*,contrary to our assumptions. It follows that necessarily *y₂* < 2410 log*a*. Consider now equation (1.1), or, in our case,

(7.9) *a* *m*(*a*,*b*)+*k* − (1 + *la* *m*(*a*,*b*) ) *y* 1 = *a* *x* 2 − (1 + *la* *m*(*a*,*b*) ) *y* 2.

Since (3.5) implies *a* *x* 2 −*x*1 > *b* *y* 1 ,wehave

*x₂* > (*y₁* +1)*m*(*a*, *b*)+*k* ≥ 2*m*(*a*, *b*)+*k*,

and so, expanding (7.9) by the binomial theorem, we find that

∑ *y* 2(( *y₂* ) ( *y₁* )) *a* *m*(*a*,*b*)+*k* + − *l* *r* *a* *rm*(*a*,*b*) ≡ 0(mod*a²* *m*(*a*,*b*)+*k* ). *r*=1 *r r*

Since *y₂* − *y₁* = *ta* *k* ,if ( α is the largest nonnegative integer such that ) *a* α divides *r*!, we β ( *yr* 2 ) ( *yr* 1 ) *rm*(*a*,*b*) find that *a* divides − *a*,for*r* ≥ 3, where

*r* β ≥ *rm*(*a*, *b*)+*k* − α>*rm*(*a*, *b*)+*k* − > 2*m*(*a*, *b*)+*k*. *a* − 1

From () () *y₂ y₁* (*y₁* + *y₂* − 1)*k* − = *ta*, 2 2 2

we conclude that

(7.10) 1+*tl* ≡ 0(mod*a* *m*(*a*,*b*) ).

Further, *b* = 1+*la* *m*(*a*,*b*) < *a* *x* 1= *am*(*a*,*b*)+*k*,whereby*l* < *ak*and so the above congru- ence implies the inequality *y₂* − *y₁* +1> *a* *m*(*a*,*b*). We conclude, therefore, that

(7.11) *a* max{*m*(*a*,*b*),*k*} < *y₂* < 2410 log*a*,

whence 3 ≤ *a* ≤ 103, 1 ≤ *k* ≤ 7and2≤ *m*(*a*, *b*) ≤ 7. To eliminate the remaining possibilities, we begin by supposing that 23 ≤ *a* ≤ 103, whence, from (7.11), 1 ≤ *k* ≤ 2, *m*(*a*, *b*) = 2, and necessarily *y₁* = 1. Again, since we may assume that *y₂* is even, necessarily *x₂* is odd. There are precisely 69 triples (*a*, *t*, *l*)fortheprimes*a* under consideration with *t* odd and satisfying (7.10) and (7.11) (30 with *k* = 1and39with*k* = 2). For the examples corresponding to *k* = 1, we deduce a contradiction to the parity of*x₂* by considering the equation*a* *x* 2= *b* *y* 2+ *c* modulo one of 3, 4, 5 or 7, unless (*a*, *b*, *c*, *y₂*) = (59, 83545, 121834, 8556) or (83, 385785, 186002, 10210), where a like contradiction is obtained modulo 13 and 11, respectively. For the examples with *k* = 2, we have that the smallest *s* ∈ N with *a* *s* ≡ 1(mod*b*) is even (again, contrary to the fact that *x₂* is odd) for all but the case (*a*, *b*, *c*, *y₂*) = (23, 25393, 254448, 5820), which leads to a contradiction modulo 3.

( We may thus suppose that 3 ) ≤ *a* ≤ 19. It is easy to see that we have *y₁* = 1unless *a*, *m*(*a*, *b*),*k* is in the set

{(3, 2, 3), (3, 3, 4), (5, 2, 3), (3, 2, 4), (3, 3, 5), (5, 2, 4), (3, 2, 5), (3, 2, 6), (3, 2, 7)} () in which case we can have *y₁* = 2(or*y₁* = 3if *a*, *m*(*a*, *b*),*k* = (3, 2, 5)). Again, we use (7.10) and (7.11) to reduce the set of possible quadruples to a manageable level and then eliminate those remaining with local arguments (though we could just as easily check to see if, in any case, *b* *y* 2+ *c* is a perfect power). Considerations modulo 3, 4, 5, 7, 8, 11 and 13 suffice to deal with all quadruples (*a*, *b*, *c*, *y₂*)other than (*a*, *b*, *c*, *y₂*) = (5, 74376, 3749, 2626) and (17, 751401, 668456, 4914). For these we obtain contradictions modulo 19 and 16, respectively. This completes the proof of Theorem 1.6. Corollary 1.7 is now immediate upon noting, if*a* = 2 *k* +1 is prime with *k* ∈ N, that the desired result follows from Proposition 2.1, unless *b* ≡ 1(mod*a*). In this latter case, we apply Theorem 1.6 to obtain the stated conclusion.

## 8 Concluding Remarks

Arguments similar to those in this paper may be applied to sharpen results of Le [Le] and Shorey [Sh] on the somewhat more general Diophantine equation

*ra* *x* − *sb* *y* = *c*,

where*a*, *b*, *c*, *r* and *s* are given positive integers (again, with *a*, *b* ≥ 2). It is also worth noting that the finiteness of the list of exceptions to Conjecture 1.2 may be shown to follow in somewhat nontrivial fashion from the *abc*-conjecture of Masser-Oesterle.´

## References

[BS] F. Beukers and H. P. Schlickewei, *The equation x* + *y* = 1 *in finitely generated groups.* Acta Arith.

(2) **78**(1996), 189–199.
[Ca] J. W. S. Cassels, *On the equation ax*− *by*= 1*.* Amer. J. Math.**75**(1953), 159–162. [Ch] E. Z. Chein, *Some remarks on the exponential diophantine equation.* Notices Amer. Math. Soc. **26**(1979), A-426, A-427. [FA] D. C. Fielder and C. O. Alford, *Observations from computer experiments on an integer equation.* In: Applications of Fibonacci numbers, Vol. 7 (Graz, 1996), Kluwer Acad. Publ., Dordrecht, 1998, 93–103.

[He] A. Herschfeld, *The equation* 2*x*− 3*y*= *d.* Bull. Amer. Math. Soc.**42**(1936), 231–234. [Kh] A. Y. Khinchin, *Continued Fractions.*3rd edition, P. Noordhoff Ltd., Groningen, 1963. [Le] M. Le, *A note on the diophantine equation axm*−*byn*= *k.* Indag. Math. (N.S.) **3**(1992), 185–191. [Lev] W. J. Leveque, *On the equation ax*− *by*= 1*.* Amer.J.Math.**74**(1952), 325–331. [Mi] M. Mignotte, *A corollary to a theorem of Laurent-Mignotte-Nesterenko.* Acta Arith.**86**(1998), 101–111. [Mi2], *Catalan’s equation just before 2000.* Preprint. [MP] M. Mignotte and A. Petho,˝ *On the Diophantine equation xp*− *x* = *yq*− *y.* Publ. Math. **43**(1999), 207–216. [Mo] L. J. Mordell, *On the integer solutions of y*(*y* +1)= *x*(*x* +1)(*x* +2)*.* Pacific J. Math.**13**(1963), 1347–1351. [Pi1] S. S. Pillai, *On the inequality* 0 < *ax*− *by*≤ *n.* J. Indian Math. Soc.**19**(1931), 1–11. [Pi2], *On ax*− *by*= *c.* J. Indian Math. Soc. (N.S.) **2**(1936), 119–122, and 215. [Pi3], *On aX*− *bY*= *by*± *ax.* J. Indian Math. Soc. (N.S.) **8**(1944), 10–13. [Pi4], *On the equation* 2*x*− 3*y*= 2*X*+3*Y.* Bull. Calcutta Math. Soc.**37**(1945), 18–20. [Pin] A. Pint ´ er,´ *On a diophantine problem of P. Erdos.˝* Arch. Math.**61**(1993), 64–67. [Po] G. Polya, ´ *Zur Arithmetische Untersuchung der Polynome.* Math. Z.**1**(1918), 143–148. [Ri] P. Ribenboim, *Catalan’s Conjecture.* Academic Press, London, 1994. [Sc] R. Scott, *On the equations px*− *by*= *candax*+ *by*= *cz.* J. Number Theory **44**(1993), 153–165. [Sh] T. N. Shorey, *On the equation axm*− *byn*= *k.* Indag. Math.**48**(1986), 353–358. [ShTi] T. N. Shorey and R. Tijdeman, *Exponential Diophantine Equations*. Cambridge, 1986. [StTi] R. J. Stroeker and R. Tijdeman, *Diophantine Equations.* In: Computational Methods in Number Theory, Math. Centre Tracts **155**, Centr. Math. Comp. Sci., Amsterdam, 1982, 321–369. [Te] N. Terai, *Applications of a lower bound for linear forms in two logarithms to exponential* *Diophantine equations.* Acta Arith.**90**(1999), 17–35. [Ti] R. Tijdeman, *On the equation of Catalan.* Acta Arith.**29**(1976), 197–209.

*Department of Mathematics* *University of Illinois* *Urbana, IL 61801* *USA* *email: mabennet@math.uiuc.edu*
