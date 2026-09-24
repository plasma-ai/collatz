*Ann. Scient. Éc. Norm. Sup.,* 4 esérie, t. 38, 2005, p. 76 à 92.

# S-UNIT POINTS ON ANALYTIC HYPERSURFACES

## BY PIETRO CORVAJA AND UMBERTO ZANNIER

ABSTRACT. – In analogy with algebraic equations with *S*-units, we shall deal with *S*-unit points in an *analytic* hypersurface, or more generally with values of analytic functions at *S*-unit points. After proving a general theorem, we shall give diophantine applications to certain problems of integral points on subvarieties of **A¹** *×* **G** *n*

*m*. Also, we shall prove an analogue of a theorem of Masser, important in
Mahler’s method for transcendence. In the course of the proofs we shall also develop a theory for those algebraic subgroups of **G** *n* *m*whose Zariski closure in **A** *n* contains the origin. Among others, we shall prove a structure theorem for the family of such subgroups contained in a given analytic hypersurface, obtaining conclusions similar to the case of algebraic varieties.  2005 Elsevier SAS

RÉSUMÉ. – En analogie avec les équations algébriques en *S*-unités, on considère ici des points *S*-unités sur une hypersurface *analytique*. On dérive d’un énoncé général des applications à des problèmes sur les points entiers des sous-variétés de **A¹** *×* **G** *n*

*m*. En plus, on déduit un analogue d’un lemme de zéros de
Masser, qui intervient dans la méthode de Mahler en transcendance. Lors de la démonstration de ces résultats, on développe une théorie des sous-groupes algébriques de **G** *n* *m* dont la clôture de Zariski dans **A** *n* contient l’origine. En particulier, on démontre un théorème de structure pour la famille de tels sous-groupes contenus dans une hypersurface analytique, en obtenant une conclusion analogue à celle du cas des variétés algébriques.  2005 Elsevier SAS

### 1. Introduction

Algebraic equations with *S*-units are now rather classical: we may recall for instance the *S*-unit equation *X₁* + *···*+ *Xn*=1 dealt with by Evertse and van der Poorten–Schlickewei, leading to Laurent’s solution [5] of a conjecture by Lang; in particular this implies that the *S*-unit points (over a number field *k*) in a subvariety *V* of **G** *n* *m*(which are the *S*-integral points for *V*) must lie in a finite number of algebraic cosets entirely contained in *V*. Here we shall deal with *S*-unit points in an *analytic* hypersurface, or more generally with values at *S*-unit points of analytic functions. (See Theorem 1 below.) Motivations for this study come from several sources. First, there is the case of power series in several variables, representing algebraic functions, evaluated at *S*-unit points; the problem is now to establish whether the values are rationals or *S*-integers in a number field. This case for instance occurs in the problem of studying the *S*-integral points on subvarieties of **A¹** *×* **G** *n* *m*; here no general analogue of Laurent’s theorem is known, even in simply described cases, like the equation *y²* =1+2 *m* +3 *n*. We shall approach some of these questions. (See corollary below.) ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE 0012-9593/01/ 2005 Elsevier SAS. All rights reserved

Then, we may recall, e.g., the “Vanishing Theorem” of D. Masser [6, Theorem], important in the applications of Mahler’s method in transcendence. That result concerns precisely analytic functions vanishing on certain special sequences of *S*-unit points. Here, with completely different methods, we have conclusions in the same direction. In a way they are less general than Masser’s (for instance we require algebraic coefficients for the series in question), but on the other hand we can deal with sequences of *S*-unit points which have no special structure, but satisfy only certain growth conditions. (See Theorem 3 below.) As in the conclusions of Laurent’s theorems, the *S*-unit points under consideration are found to lie in a finite union of *algebraic* cosets in **G** *n* *m*, entirely contained in the hypersurfaces in question. (In a different language, this represents also conclusion (ii) in Masser’s Theorem in [6].) Here, the algebraic cosets important for us are those containing the origin in their Zariski closure in **A** *n* (see the definitions below). We have a structure theorem for these cosets (see Theorem 2), which represents the analogue of what is known in the algebraic case (see [8]); however we have found the analysis rather more delicate in the present case of analytic varieties. A study of similar problems in the one-variable case had been started in [3]; the conclusions were much simpler, due among others to the fact that the proper cosets of **G***m*are just points. The higher dimensional situation presents several new features.

**Notation and statements.** We let *K* be a number field and *S* be a finite set of absolute values of *K* containing the archimedean ones. For every place *v* of *K* we denote by *|·|v*a continuation of it to **Q**¯ and normalize it “with respect to *K*”: according to this normalization, for ∑ *x ∈ K* *×*

the ∏ absolute logarithmic Weil height reads *h*(*x*)=*v*log + *|x|v* 1 and the product formula *v|x|v*=1holds. We note that these conditions determine uniquely our normalizations. We also note that even in the archimedean case the triangle-inequality holds with these normalizations. In fact, the present absolute value is obtained from the usual one by raising to a power between 0 and 1. We fix an absolute value *ν* of *K* and denote by **C***ν*a completion of an algebraic closure of *Kν*. Our notion of convergence, unless otherwise specified, refers to **C***ν*. We also define the *S*-height of a non zero element *x ∈ K* *×* to be

∑ *hS*(*x*)= log + *|x|v.* *v/∈S*

For *S*-integers this height vanishes, so it gives a measure of “how far” *x* is from being an *S*-integer. For a vector **z** =(*z₀,z₁,...,zh*) *∈ K* *h*+1 *\{*0*}* (*h* 1), we define *h*(**z**) as the usual projective logarithmic height. We put *h*(0) := *h*((0 : 1)) = 0. Also, we denote by *h*ˆ(**z**) (resp. *h*ˆ*S*(**z**)), the sum of the *h*(*zi*) (resp. *hS*(*zi*)), 0 *i h*. Moreover, we put, for an absolute value *v*, *||***z***||v*:= max*{|z₀|v,...,|zh|v}*. Throughout, we put *H*(*·*)=exp( ∑ *h*(*·*)) and *HS*(*·*)=exp(*hS*(*·*)). We shall consider power series**i***a***iX** **i** *∈* **C***ν*[[ *X₁,...,Xn*]] where, as usual, for a multiindex **i** =(*i₁,...,in*), we put **X** **i** := *X₁* *i* 1 *···Xn* *i* *n*, *‖***i***‖* := max*{i₁,...,i* *n}*. We shall normally assume that the relevant series are convergent in a neighborhood of the origin in **C** *n* *ν*. Usually we shall consider points **x** with nonzero coordinates in some field *K*, and view them as points of **G** *n* *m*(*K*), so operations are intended to be made coordinatewise. We shall use the familiar “little o” and “big O” notations.

1 As usual, log + *t* =max(0*,*log*t*) for a *t>*0.

### 78 P. CORVAJA AND U. ZANNIER

Our main result is the following theorem, where by “coset” **u***H* we refer to a coset for some connected algebraic subgroup *H* of **G** *n*

*m*. In Section 2 we shall briefly recall standard notation
and basic facts about the corresponding theory. ∑ **i** THEOREM 1. – *Let f*(**X**)=**i***a***iX** *be a power series with algebraic coefficients in* **C***ν* *converging in a neighborhood of the origin in* **C** *n* *ν. Let S be a finite set of absolute values of*
*K containing the archimedean ones. Let* **x***h*=(*xh*1*,...,xhn*)(*h* =1*,*2*,...*) *be a sequence in*
*×n* *K, tending to zero in Kνnand such that f*(**x***h*) *is defined and belongs to K. Suppose that*:

(1) *Fo r i* =1*,...,n, we have hS*(*xhi*)+*hS*(*x*
*−* *hi* 1 )=o(*h*(*xhi*)) *as h →∞.*

(2) *h*ˆ(**x***h*)=O(*−*log(max*i|xhi|ν*))*.*
(3) *hS*(*f* (**x***h*)) = o(*h*(**x***h*))*.*
(4) *h*(*f* (**x***h*)) = O(*h*(**x***h*))*.*
⋃*r* *Then there exist a finite number of cosets* **u₁***H₁,...,***u***rHr⊂* **G***msuch that {***x***h}h∈***N***⊂* *n*

*i*=1**u***iHiand such that, for i* =1*,...,r, the restriction of f*(**X**) *to* **u***iHicoincides with a* *polynomial in K*[**X**]*.*

Here, as in the sequel, the “restriction” may be interpreted both formally and in the sense of functions near the origin. We pause on the meaning of the cumbersome conditions in the theorem. Condition (1) states that the coordinates of **x***h*“tend” to be *S*-units. (In fact, the vanishing of both *hS*(**x**) and *hS*(**x** *−*1 ) characterizes *S*-units.) In most of our applications (e.g. Theorem 3 below) we shall deal with *S*-units, so (1) will be automatic. Condition (2) is crucial and states that the *ν*-adic contribution to the height of **x***h*is not negligible for *h →∞*,for*each* coordinate *xhi*. In analogy with condition (1), conditions (3) and (4) mean that the values *f* (**x***h*) tend to be *S*-integers with not too large height. Theorem 1, involved as it is, yields nevertheless some diophantine conclusions, as for instance the following corollary on sums of *S*-units which are perfect *d*th powers.

COROLLARY.–*Let d ∈* **N***, δ>*0*. Let* Σ *be a set of points* **x** =(*x₁,...,xn*) *∈* (*OS* *∗* ) *n* *such* *that*:

(i) *|x₁|ν*(max*j* 2*|xj|ν*)*H*(**x**)
*δ* *.* (ii) *There exists y* = *y***x***∈ K with x₁* +*···*+ *xn*= *y* *d* *.* *Then* Σ *is contained in a finite union of algebraic translates* **u***H ⊂* **G** *n* *m,* **u** *∈* (*OS* *∗* ) *n* *,H⊂* **G** *n* *m* *an algebraic subgroup, such that, for a P* = *P***u***H∈ K*[*X₁* *±*1 *,X₂,...,Xn*] *and a c* = *c***u***H∈ K,* *we have X₁* +*···*+ *Xn*= *cX₁P* (*X₁,...,Xn*) *d* *, as functions in K*[**u***H*]*.*

Condition (i) on the “dominant term”, which amounts to condition (2) in Theorem 1, is probably not needed, but it seems a very difficult problem to remove it. Note that the conclusion is rather restrictive on the relevant translates **u***H*, and admits a partial converse. See also [9] for this corollary and for the following general conjecture on integral points on subvarieties of **A¹** *×* **G** *n* *m*: *let V be an irreducible subvariety of* **A¹** *×* **G** *n* *mwith a Zariski-dense* *set of S-integral points, such that the projection π*: *V →* **G** *n* *mis finite. Then π*(*V*) *is an algebraic* *translate* **u***H and there exist an integer d* 1 *and a morphism τ* : *H→V such that* **u**[*d*]=*π ◦ τ*. (Here [*d*] denotes the *d*th power map.) The conjecture is true for dim*V* =1as may be shown,

e.g. by Siegel’s Theorem on integral points (see [9]); Theorem 1 quickly yields another solution of this case: one reduces to the integral solutions for an equation *F* (*x, y*)=0, where *x* is an *S*-unit. Taking for *f* in Theorem 1 an expansion of *y* as a Puiseux series gives the conclusion. We leave the details to the interested reader. The corollary allows to prove easily the finiteness of solutions to diophantine equations such as *y²* =1+2
*m* +6 *n* (one takes either the infinite absolute value or the 2-adic one as the case

e SÉRIE– TOME 38 – 2005 – N*◦*1

may be); see also [4], especially the corollary therein, for this and more general equations. On the contrary, the apparently similar equation *y²* =1+2 *m* +3 *n* is not known to have only finitely many integer solutions; our method does not apply since the required growth conditions may be not verified; what can be deduced from the present corollary is that, for any possible infinite sequence (*m, n, y*) of integral solutions, the ratio *m*log 2*/n*log 3 converges to 1. A situation of Theorem 1 which has been implicitly investigated in [6] is when *f* (**x***h*)=0for a sequence of *S*-unit points **x***h*. Note that in this case conditions (1), (3) and (4) are automatically verified. We shall emphasize this relevant special case in Theorem 3 below. We remark that Masser’s Theorem is quite relevant in Mahler’s method for transcendence. In this respect we also remark that Mahler’s method applied to our function *f* would yield, with the assumptions above, that *f* coincides with an algebraic function on the sequence *{***x***h}*. In this situation, both an application of Masser’s Theorem or of Theorem 1 (as the case may be) give further sharper conclusions. Especially in the treatment of the case *f* (**x***h*)=0, a prominent role is played by the class of tori *H* such that *f* (**X**) vanishes on some coset **u***H*. (It turns out that this vanishing may be interpreted both formally or as a function near the origin.) In other words, we are interested in the cosets of subtori of **G** *n* *m*which near the origin are contained in a certain analytic hypersurface. In the case when “analytic” is replaced by “algebraic”, a structure theorem is known: given an algebraic variety *Z ⊂* **G** *n* *m*, there are only finitely many tori *H* such that some coset **u***H* is contained in *Z* and is maximal for this property (see, e.g. [1]; see also [2] for another argument, valid also in the case of abelian varieties). Such a statement is not generally true in the analytic case (see Section 2 for a simple counterexample). However, the tori which appear in our context have the further property of containing a sequence converging to the origin; hence we restrict our considerations to the class of tori *passing through zero*, in the sense of Definition 1 below. For this class of tori, the mentioned finiteness theorems valid in the case of algebraic varieties generalize to an analytic hypersurface *V* (around the origin), defined by *f* (**x**)=0. In fact, we shall prove a structure theorem saying that in the set of maximal cosets **u***H* contained in *V*, only finitely many tori *H* appear, and for fixed *H* the set of cosets is parametrized by an algebraic variety. This will be relevant for the last conclusion of Theorem 1 as well as for the special case when we assume *f* (**x***h*)=0(e.g. Theorem 3). In this last case in particular, this will imply the existence of an algebraic variety *Z⊂V*, depending only on *f* (**X**) but not on the sequence of points, containing almost all the points in our sequence. Moreover, the points will be contained in a finite number of cosets, each entirely contained in *Z*. (While *Z* depends only on *f*, the cosets may depend on the sequence.) We shall state precisely all of this in the following two theorems (as well as in Section 2).

THEOREM 2. – *Given a power series F ∈* **C**[[**X**]]*, the set of tori H ⊂* **G** *n* *msuch that* (i) *the* *Zariski closure of H in* **A** *n* *contains* 0*,* (ii) *for some* **u** = **u***H, F vanishes on* **u***H and* (iii) *no* *coset larger than* **u***H verifies* (ii)*, is a finite set.* *Also, for a given torus H satisfying* (i)*,thesetof***u** *∈* **G** *n* *msuch that F* =0*on* **u***H is an* *algebraic set.*

In fact, the last conclusion, which proves the existence of the algebraic variety *Z* alluded to above, may be further specified (see Theorem 6 below). ∑ **i** THEOREM 3. – *Let f*(**X**)=**i***a***iX** *be a power series with algebraic coefficients in* **C***ν* *converging in a neighborhood of the origin in* **C** *n* *ν. Let S be a finite set of absolute values of*
*K containing the archimedean ones. Let* **x***h*=(*xh*1*,...,xhn*)(*h* =1*,*2*,...*) *be a sequence of*
*×n*ˆ( *S-units in K, tending to zero in Kνnand such that f*(**x***h*)=0*. Suppose also that h* **x***h*)= O(*−*log(max*i|xhi|ν*))*.*

*Then there exist a finite number of cosets* ⋃ **u₁***H₁,...,***u***rHr⊂* **G** *n* *mon which f vanishes and* *r* *such that {***x***h}h∈***N***⊂i*=1**u***iHi.* *Moreover, the tori H₁,...,Hrdepend only on f, not on the sequence {***x***h}.*

Note that we do not have the last conclusion in Theorem 1; namely, in that case the tori might depend *apriori*on the sequence *{***x***h}*.

*Remark*. – As in Theorem 1 of [3], the Taylor coefficients of *f* (**X**), though algebraic, are allowed to generate an infinite degree extension of **Q**.

### 2. Subgroups of G

*n* *m***passing through** 0 **and corresponding restriction of power series**

In this section *K* will denote any field of characteristic zero. We briefly recall the structure of algebraic subgroups of **G** *n* *m*(see [8]). Let *H* be such a subgroup. Then *H* is defined by binomial equations *X₁* *a* 1 *···Xn* *a* *n*=1, where (*a₁,...,an*) varies through a lattice (possibly of rank *<n*) Λ=Λ*H⊂* **Z** *n*. In this way we obtain a 1–1 correspondence between algebraic subgroups of **G** *n* *m*and sub-lattices of **Z** *n*. Also, we have dim*H* +rankΛ=*n*. The group *H* is connected (i.e. is an irreducible variety) precisely if Λ is *primitive*,i.e.**Z** *n* */*Λ is torsion-free. When *H* is connected, we also say it is a *torus*. In any case, *H* is a direct product of a finite group by its connected component of the identity, which is a torus. By *coset* we shall mean a translate of a torus by a point. When *H* is a torus we also have an algebraic group isomorphism *H ∼*= **G** dim *m* *H* given by a parametrisation

*Xi*= **t** **u***i*
*,i*=1*,...,n,* **t** =(*t₁,...,tk*)*,*

where *k* =dim*H*, the vectors **u***i*lie in **Z** *k* and the column vectors of the matrix whose row vectors are the **u***i*are a basis for the orthogonal complement of Λ*H*in **Z** *n*. The class of algebraic subgroups of **G** *n* *m*which will appear in our setting are those containing the origin in their topological closure (for the valuation *ν*)in**A** *n* *⊃* **G** *n*

*m*. The main reason lies in
the assumptions of Theorem 1, involving a sequence converging to the origin. We shall analyse this class of groups, which appears to have properties rather relevant for our applications.

DEFINITION 1. – We say that an algebraic subgroup *H ⊂* **G** *n* *mpasses through* 0 if the Zariski closure of *H* in **A** *n* contains (0*,...,*0).

We note that a subgroup *H* passes through 0 if and only if the same property is true for at least one among its translates, in which case it is true for all translates.

PROPOSITION 1. – *The following conditions are equivalent for a torus H.*

(i) *H passes through* 0*.* (ii) *The lattice* Λ*Hdoes not contain any nonzero vector with all its coordinates* 0*.*
(iii) *There exists a parametrisation ϕ*: **G** *k* *m→ H as above*

*Xi*= **t** **u***i*
*,i*=1*,...,n,* **t** =(*t₁,...,tk*)*,*

*where the vectors* **u***i∈* **Z** *k* *have all their coordinates >* 0*.*

(iv) *There exists a point* (*x₁,...,xn*) *∈H∩***C** *n* *νwith |xi|ν<* 1 *for i* =1*,...,n.*

(v) *There exists a sequence in H ∩***C**
*n* *νconverging to* (0*,...,*0) *in the ν-adic topology.*

*Proof. –* To prove that (i) implies (ii), suppose that Λ*H*contains a nonzero vector (*a₁,...,an*) in the first orthant, i.e. with *ai*0 for *i* =1*,...,n*. By definition, the function *X₁* *a* 1 *···Xn* *a* *n−* 1 vanishes on *H*. On the other hand, this function is a polynomial and therefore it must vanish on the Zariski closure of *H* on **A** *n*, proving that this closure does not contain the origin. To prove that (ii) implies (iii) requires more work. We start by proving the following

CLAIM.–*Let V ⊂* **R** *n* *be a vector space not containing any nonzero vector in the first orthant.* *Then its orthogonal complement in* **R** *n* *contains a basis in the interior of the first orthant.*

To prove the claim, we first consider a weak form of it, namely we show that the orthogonal complement *V* *∗* to *V* contains a nonzero vector in the first orthant. Let **v₁***,...,***v***r∈* **R** *n* be a basis for *V*.Weviewthe**v***i*as row vectors of a matrix *M* and define **w₁***,...,***w***n∈* **R** *r* to be the column vectors of *M*. Consider the convex span *W* of the **w***i*, namely

{ ∑} *W* := *x₁***w₁** +*···*+ *xn***w***n*: *xi*0*, xi*=1*.*

Naturally, *W* is a compact subset of **R** *r* and we contend that it contains the origin. Assume the contrary, and take a vector **z** *∈ W* of minimal norm. Then **z** *r* ,wehave =0and, denoting by (*·,·*) the euclidean scalar product in **R** (**z***,* **w**) 0*,* for all **w** *∈ W.*

In fact, if (**z***,* **w**)=*−s<*0 for a **w** *∈ W*, consider **z**(*t*):=*t***w** +(1*− t*)**z** for a real positive *t<*1.Wehave**z**(*t*) *∈ W* and *|***z**(*t*)*|* 2 = *t²|***w***|* 2 +(1*− t*) 2 *|***z***|* 2 *−* 2*t*(1 *− t*)*s*. Denoting by *f* (*t*) the right side, we see that *f*(0) = *|***z***|* 2 and *f* *′*

(0) = *−*2*|***z***|* 2
*−* 2*s<*0. Therefore *f* (*t*) *< |***z***|* 2 for small positive *t*, contradicting the minimality of *|***z***|* for **z** *∈ W*. (This argument is fairly standard.) If **z** =(*z₁,...,zr*) we then have that *z₁***v₁** + *···*+ *zr***v***r*is a nonzero vector lying in the first orthant (namely, all of its coordinates are nonnegative): in fact, its coordinates are just the scalar products (**z***,* **w***i*). Thus we have a contradiction, proving that *W* contains in fact the origin. Take an equation *y₁***w₁** + *···*+ *yn***w***n*=0 with nonnegative *yi*having sum equal to 1. The vector **y** =(*y₁,...,yn*) is nonzero, lies in the first orthant, and is orthogonal to *V*, proving the weak form of the claim. To prove the full claim, take a vector**v** *∗* *∈ V* *∗* in the first orthant, having a maximum number of nonzero coordinates. We show that in fact all of its coordinates are positive. Assume the contrary and renumber coordinates to assume **v** *∗*
=(*x₁,...,xh,*0*,...,*0), where *xi>* 0 for *i* =1*,...,h*.
Define *U ⊂* **R** *n−h* to be the image of *V* *∗* under the projection on the last *n − h* coordinates. Suppose that *U* has a nonzero vector **u** in the first orthant of **R** *n−h* and let **u** *′* *∈ V* *∗* be a vector whose projection is **u**. Then we see that, for small positive *t*, the vector **v** *∗* + *t***u** *′* *∈ V* *∗* has at least *h* +1positive coordinates and lies in the first orthant, a contradiction with the maximality of *h*. Therefore *U* has no nonzero vectors in the first orthant. By the weak form of the claim, proved above, applied this time to *U*, there exists a nonzero vector **w** *∈* **R** *n−h*, in the first orthant, which is orthogonal to *U*. Consider now the vector **w** *′* *∈* **R** *n* whose first *h* coordinates are 0 and whose projection on the last *n − h* coordinates is **w**. Then **w** *′* is nonzero, lies in the first orthant and is orthogonal to *V* *∗*, namely lies in *V*, against the assumption. This contradiction therefore proves that **v** *∗* has strictly positive coordinates. In particular, a whole neighborhood of **v** *∗* in **R** *n* lies in the interior of the first orthant. Intersecting this

neighborhood with *V* *∗*, we get a nonempty open subset of *V* *∗* contained in the interior of the first orthant. Since every nonempty open subset of a real vector space contains a basis of it, the claim finally follows.

We can now apply the claim to the real vector space *V* spanned by Λ*H*. Observe that *V* cannot contain any nonzero vector in the first orthant: in fact, assume the contrary, and let **v** be such a vector. Renumbering coordinates, we may assume that **v** has the first *h* coordinates equal to 0 and has the remaining coordinates strictly positive. The subspace of *V* consisting of vectors with vanishing first *h* coordinates is defined over **Q**, whence its rational points are dense in it. Since **v** lies in this space, there exists a rational nonzero vector in *V* contained in the first orthant. But then, by multiplying this vector by a suitable positive integer, we would obtain a nonzero vector in Λ*H*, contained in the first orthant, against the present assumption. In virtue of the claim, we thus obtain a basis for the orthogonal *V* *∗*, contained in the interior of the first orthant. Since *V* *∗* is also defined over **Q**, we obtain an integral primitive vector **w₁** in *V* *∗* having strictly positive coordinates. Complete now, as is certainly possible, **w₁** to a basis **w₁***,...,***w***k*for the lattice *V* *∗* *∩* **Z** *n*. Replacing if necessary **w***i*by **w***i*+ *N***w₁** for *i* =2*,...,k*, where *N* is a sufficiently large positive integer, we may assume that all the **w***i*lie in the first orthant. We now define the matrix **u₁***,...,***u***n*(where **u***i∈* **Z** *k* ) as the transpose of the matrix formed with **w₁***,...,***w***k*and consider the map

*ϕ* : **G** *k* *m→* **G** *n* *m,* **t** **u**1 *,...,***t** **u***n* )*.* *→* (**t** This map is plainly regular and is an algebraic group homomorphism. Its image is contained in *H*, since the **w***i*are orthogonal to Λ*H*. Note also that

*k* =: dim*V* *∗* = *n −* dim*V* = *n −* rank Λ*H*=dim*H.*

Since the **w***i*are linearly independent and since *H* is a torus, the map is dominant, whence, being a group homomorphism, is surjective; moreover, the fact that the vectors **w***i*are a basis for the lattice orthogonal to Λ*H*(and not merely for *V* *∗* ), easily implies that it is injective. This finally proves that (ii) implies (iii). Now, suppose given a parametrisation *ϕ* satisfying the stated conditions and choose **t** = (*t₁,...,tk*) *∈* **G** *k* *m*with *|ti|ν<* 1. Plainly the point (*x₁,...,xn*):=*ϕ*(**t**) has the required property, proving that (iii) implies (iv). Next, starting from a point (*x₁,...,xn*) as in (iv), the sequence of its positive powers converges to the origin. This proves the implication (iv) =*⇒* (v). Finally, that (v) implies (i) is clear, since a Zariski closed subset of **A** *n* (**C***ν*) is closed also for the *ν*-adic topology. ✷

*Remark*. – In the arithmetical results of the present paper, we shall often need to work with the restriction of a power series *F ∈ K*[[**X**]] to suitable algebraic subgroups or cosets passing through 0. The parametrisation occurring in (iv) of the preceding lemma, combined with the next simple lemma, allows us to view such a restriction as a new power series in *K*[[**t**]] : we thus reduce to work on a smaller power of **G***m*. A parametrisation *ϕ* as in the proposition sends a torus in **G** *k* *m*passing through 0 in a subtorus of *H* with the same property. Note however that there may exist proper subtori *H* *′* *⊂ H* such that *H* *′* passes through 0 but *ϕ* *−*1 (*H* *′* ) does not! (Consider,

e.g. the example *H* := *{x* = *z}⊂***G³***m*, *H*
*′* := *{x* = *y* = *z}* and *ϕ*(*t, u*)=(*tu, tu²,tu*).) This phenomenon slightly complicates the proof of Theorems 4, 5 below.

LEMMA 1. – *Let H ⊂* **G** *n* *mbe a torus passing through* 0*. Then, for every given monomial in* *K*[[**X**]]*, there exist only finitely many monomials having the same restriction on H.*

*Proof. –* By Proposition 1, there exists *P* := (*x₁,...,xn*) *∈ H* with *‖P ‖ν<* 1. Observe **i** deg**X** **i** *iν₁*+*···*+*in* **i** that *|***X** (*P*)*|ν‖P ‖ν*= *‖P ‖*. Therefore the values **X** (*P*) tend *ν*-adically to 0, whence at most a finite number of them can assume the same value on *P* and a fortiori on the whole *H*. ✷

We observe that, given a parametrisation *ϕ* : **G** *k* *m→ H* as in Proposition 1, (iii), two monomials in **X** have the same restriction to *H* if and only if their composition with *ϕ* produces the same monomial in **t**. This same positivity, together with Lemma 1 implies that, for a power series *F ∈ K*[[**X**]],the composition *F ◦ ϕ* is again a power series, in *K*[[**t**]]. This power series represents the restriction of *F* to *H*, through the given isomorphism *H ∼*= **G** *k*

*m*. The restriction of *F* to a coset **u***H* will be
simply the restriction to *H* of the power series *F* (**uX**). Observe that in this way, if *H* passes through 0, we can always define the restriction to **u***H* of a formal power series, regardless of convergence in any topology. In other words, we do not need that the series represents a function in order to define its restriction to **u***H*. Actually, one can define the restriction even without a parametrization as above, simply by grouping together monomials which have the same restriction to *H*. We shall make this precise in a moment.

DEFINITION 2. – For an algebraic subgroup *H ⊂* **G** *n* *m*, we say that two monomials are equivalent with respect to *H* if their restrictions to *H* are equal functions, namely if their difference belongs to the ideal defining *H* as an algebraic variety.

We can now define the concept of *normal form* of a formal power series with respect to *H*. ∑ **i** DEFINITION 3. – Let *F* = *a***iX** *∈ K*[[ *X₁,...,Xn*]] be a formal power series. We say that *F* is in normal form with respect to *H* if the monomials which appear in *F* with nonzero coefficient are inequivalent with respect to *H*.

The above lemma implies that given any power series *F*,wemay*normalize* it, by grouping together the monomials which are equivalent with respect to *H*. Namely, by the lemma, each ∑ equivalence class of monomials is a finite set, hence the sum ∑ *aC*:=**Xi***∈Ca***i**is well defined for every class *C*. Hence the power series *G* :=*CaC***X***C*, where **X***C*runs through a set of representatives for the equivalence classes, is in normal form with respect to *H* and has the same restriction to *H* as *F*. Now, first, we stress that the set of representatives is quite arbitrary. Second, we remark that this notion is referred to formal power series; however it is easily seen that in the case when *F* converges absolutely near the origin, any of its normal forms coincides with *F* as a function in the intersection of *H* with the relevant convergence region. These notions automatically extend to the case of a coset **u***H* in place of a torus *H*: it suffices to argue with *H* in place of **u***H* and with the series *F* (**uX**) in place of *F* (**X**). Note that the relevant equivalence classes are the same as before. Let *F ∈ K*[[**X**]] be a formal power series over the field *K*. We shall consider the family of cosets **u***H* (for a torus *H* passing through 0), such that the restriction of *F* to **u***H* vanishes. We have the following simple criterion for this vanishing. ∑ **i** PROPOSITION 2. – *Let f*(**X**)=**i***a***iX** *∈ K*[[**X**]] *and let H be a torus passing through* 0*.* *Suppose that the restriction of f*(**X**) *to* **u***H coincides with a polynomial* (*resp. vanishes*)*. Then,* *for all but finitely many* (*resp. for all*) *classes C of equivalence of monomials, with respect to H,*

*we have* ∑ *a***iu** **i** =0*,* **Xi***∈C*

*the sum being finite for each C.*

The proof is immediate using the parametrisation *ϕ* and the preceding lemma. (A proof may be also obtained directly by invoking the concept of normal form, just introduced.) As a matter of fact, the same arguments prove that, when the power series is convergent *ν*-adically, the same criterion holds if we interpret the restriction of *F* in the usual sense, i.e. considering it as a function. We state this fact separately. *′* ∑ **i** PROPOSITION 2.–*Let f*(**X**)=**i***a***iX** *∈* **C***ν*[[**X**]] *be convergent in a neighborhood U of* *the origin in* **C** *n* *ν, and let H be a torus passing through* 0*. Suppose that f*(**X**) *coincides with a* *polynomial* (*resp. vanishes*) *on U ∩***u***H. Then, for all but finitely many* (*resp. for all*) *classes C* *of equivalence of monomials, with respect to H, we have*

∑ *a***iu** **i** =0*,* **Xi***∈C*

*the sum being finite for each C.*

We shall now prove a structure theorem for the set of cosets on which a given power series vanishes.

DEFINITION 4. – We shall say that a coset **u***H* is *maximal for F* if *F* vanishes on **u***H* but does not vanish on any strictly larger coset **u***H* *′*, where *H* *′* is a torus containing *H* properly.

For dimensional reasons, every coset on which *F* vanishes is contained in a maximal one for

*F*. In the case of algebraic varieties (e.g. if the power series is a polynomial), some finiteness results have been proved for the set of tori *H* occurring in a maximal coset; see for instance [1] (and also [2] for another proof, valid also in the context of abelian varieties). In the present situation, it is a fundamental assumption
∏ that the relevant tori pass through 0. Without this proviso, examples like *F* (**X**):=**i**(1 *−* **X** **i** ), where **i** varies on **N** *n* show that we may have vanishing on an infinite family of maximal tori.

THEOREM 4. – *Given a power series F ∈ K*[[**X**]]*, the set of tori H passing through* 0 *and* *such that, for some* **u** = **u***H, the coset* **u***H is maximal for F, is a finite set.*

It will be convenient to prove a more general fact. To state it, let *Z* be an affine irreducible variety over the field *K* and let Γ *⊂* **G** *n* *m*be a subtorus. We prove:

THEOREM 5. – *Given a power series G*(**z***,* **X**) *∈ K*[*Z*][[**X**]]*, the set of tori H ⊂* Γ*, H passing* *through* 0*, with the property that there exists* **u** *∈ Z such that H is a maximal subtorus of* Γ *on* *which G*(**u***,* **X**) *vanishes, is a finite set.*

To deduce Theorem 4 from this statement, just take *Z* =Γ=**G** *n* *m*and *G*(**z***,* **X**):=*F* (**zX**) (componentwise multiplication).

*Proof of Theorem* 5*.–*We start by recalling a well-known fact, whose proof we give for
completeness. We shall say that (*x₁,...,xn*) (*y₁,...,yn*) if *xiyi*for *i* =1*,...,n*.This
defines a partial order on **R** *n*.

CLAIM.–*Given a subset A⊂***N** *n* *, the set of minimal points in A for the above defined order* *relation, is a finite set.*

We argue by induction on *n*, the claim being clear for *n* =1. Suppose by contradiction that there exists an infinite set *A* *′* *⊂A*of minimal points, and let (*x₁,...,xn*) be one of them having a minimal first coordinate. Every other point (*y₁,...,yn*) *∈A* *′* has *y₁ x₁*, whence must verify *y* *i<xi*for at least one index *i ∈{*2*,...,n}*. Going to an infinite subset, we may assume that a given coordinate, say *yn*, is bounded and, going to a smaller, but still infinite, subset, we may assume that *yn*= *c* is fixed. Now we get a contradiction with the inductive assumption. ✷

To prove the theorem, we shall argue by induction on *m* := dim Γ, the result being clear for *m* =0. Suppose now that *m* 1 and that the statement is true up to *m −* 1. We now argue by a second induction, this time on dim*Z*. It turns out to be convenient to start the induction with the case of an empty *Z*,i.e.dim*Z* = *−*1. In this case the set of relevant tori is empty as well, so the theorem is true. We now assume that *Z* is nonempty and that the statement has been proved for Γ and all varieties of dimension smaller than dim*Z*. ∑ Let *Z,*Γ*,G* be as in the statement and put *G*(**z***,* **X**)=**i***a***i**(**z**)**X** **i**. We start by replacing *G*(**z***,* **X**) by a possibly different series obtained by removing certain terms appearing in *G*.Welet *C* be an equivalence class of monomials with respect to ∑ Γ (see Definition 2 above) and consider the sum**Xi***∈Ca***i**(**z**). If this sum is zero in *K*[*Z*], we throw away the entire class from *G* and otherwise we simply leave unchanged all the terms corresponding to ∑

*C*. We do this for all
classes, obtaining a series *G* *∗* (**z***,* **X**)=**i***a* *∗* **i**

(**z**)**X** **i**. Note that the restriction of *G*(**z***,* **X**) to *Z ×*Γ
coincides with the restriction of *G* *∗* (**z***,* **X**) to *Z ×* Γ; in particular, for all **u**, *G*(**u***,* **X**) vanishes on a subtorus *H* of Γ if and only if the same holds for *G* *∗* (**u***,* **X**). Hence it is sufficient to prove our ∑ contention for *G* *∗* in place of *G*. Also, note that by construction a sum**Xi***∈Ca* *∗* **i**

(**z**) vanishes if
and only if all of its terms vanish. We define *A* to be the set of vectors **i** such that the monomial **X** **i** has a nonzero coefficient *a* *∗* **i**in the formal power series *G* *∗* (**z***,* **X**). We may assume that *G* *∗* is nonzero, since otherwise the result is plainly true; hence we may assume that *A* is nonempty. We define *A* *′* to be the (finite) set of minimal vectors in *A*, with respect to the above defined partial order relation. Let **u** *∈ Z*(*K*) and let *H* be a maximal torus for the stated property, so in particular *G* *∗* (**u***,* **X**) vanishes on *H* (but not on larger tori contained in Γ). We distinguish two cases. *First case*:∑*there exists a class C with respect to* Γ*, C corresponding to some vector in A* *′* *,such* *that the sum***Xi***∈Ca* *∗* **i**

(**z**) *vanishes at* **u***.* Each of these conditions, which are finite in number,
defines a finite number of proper subvarieties ∑ ∑ *Zj*of *Z*, i.e. the components of a hypersurface **i** *a* *∗*

(**z**)=0 in *Z*. Note that **i** *a*
*∗*

(**z**) is not identically zero: this is because of
**X** *∈C* **i X** *∈C* **i** our construction of *G* *∗* and because *C* contains at least one monomial corresponding to some vector in *A*. Restricting the coefficients of *G* *∗* to each of these components gives rise to finitely many power series *Gj∈ K*[*Zj*][[**X**]], to which we may apply the inductive assumption. In fact, dim*Zj<* dim*Z*, since *Z* is irreducible. Also, note that (for given **u** *∈ Zj*(*K*)) *H* remains *a* *fortiori* maximal even with respect to the new series. In this case, the proof is concluded. ∑ *Second case*: *no sum***Xi***∈Ca* *∗* **i**

(**z**)*, where C contains some monomial corresponding to a*
*vector in A* *′* *, vanishes at* **u***.* This case requires further work. Since *H* passes through 0, by Proposition 1 there exists a vector **v***H∈* **Z** *n* with strictly positive coordinates and orthogonal to Λ*H*.Let*A* *′′* be the subset of **i** *∈A*such that the scalar product (**i***,* **v***H*) is minimal. This subset is nonempty, since (**i***,* **v***H*) is a nonnegative integer for **i** *∈A*.We contend that *A* *′′* *⊂A* *′* : in fact, if **i** *∈A* *′′* and **j** *∈A*is distinct from **i**, we get (**j***,* **v***H*) (**i***,* **v***H*), whence (**j** *−* **i***,* **v***H*) 0, proving that **i** *−* **j** cannot have only nonnegative coordinates. Therefore *A* *′′* *⊂A* *′*, whence in particular, in virtue of the claim, the set *A* *′′* is finite (and nonempty).

Fix **j** *∈A* *′′* and define ∑ *E* as the equivalence class of **X** **j** with respect to *H*.Inviewof Proposition 2, the sum**Xi***∈Ea* *∗* **i**

(**u**) vanishes. On the other hand, the class *E* is a finite union
of equivalence classes with respect to Γ, since *H ⊂* Γ. Since the subsum corresponding to the equivalence class *C* of **j** with respect to Γ is nonzero (in fact we are in the “second case” and **j** *∈A* *′′* *⊂A* *′* ), there must be another class *C*¯ *⊂ E*, with respect to Γ, such that the corresponding subsum is also nonzero. Therefore there exists ¯**j** *∈A*such that **j** *−*¯**j** *∈* Λ*H\*ΛΓ. In particular **j** *−*¯**j** is orthogonal to **v***H*, whence ¯**j** *∈A* *′′* *⊂A* *′*. Observe that, since **j** and ¯**j** are (distinct) elements of the finite set *A* *′*, the vector **y** := **j** *−* ¯**j** is nonzero and lies in a finite set independent of *H*. For every such **y** we consider the (*m −* 1)- dimensional subtorus Γ**y***⊂* Γ given by the connected component of the identity in the group defined by the equation **X** **y** =1 in Γ. Note that the lattice associated to such a group is **Zy** +ΛΓ*⊂* Λ*H*,so*H* is contained in the group. Since however *H* is connected, it must be contained in the connected component of the identity; in other words, Γ**y***⊃ H*. We may now apply the inductive assumption (with respect to *m*), with Γ**y**in place of Γ. Observe that, since there are only finitely many **y** to consider, only finitely many Γ**y**may arise in this way. Also, if *H ⊂* Γ**y**is maximal for Γ (relative to **u**), a fortiori it is maximal for Γ**y**(again relative to **u**), concluding the proof. ✷

We now complete the proof of Theorem 2, by recalling:

THEOREM 6. – *Given a torus H, there exists an algebraic set UH ⊂* **G** *n* *mwhose points are* *pairwise inequivalent modulo H, and such that F*(**X**) *vanishes on a coset* **u***H if and only if* *there exists* **u** *′* *∈ UH with* **u***H* = **u** *′*

*H.*
The proof is implicit in the proof of [1, Theorem 1(a)], since by Proposition 2 the set of **u** *∈* **G** *n* *m*such that *F* (**X**) vanishes on **u***H* is an algebraic set. ✷

### 3. Proof of Theorem 1

A fundamental tool will be a consequence of the Subspace Theorem, proved as Theorem 4 in [3]. For the reader’s convenience we recall the result as the following

LEMMA 2. – *Let K be a number field, S a finite set of absolute values of K containing the* *archimedean ones, ν be an absolute value from S, be a positive real number, N* 0 *an integer.* *Finally, let c₀,...,cN∈ K*¯ *∗* *.Forδ>*(*N* +2)*, there are only finitely many* (*N* +1)*-tuples* **w** =(*w₀,...,wN*) *∈* (*K* *∗* ) *N*+1 *such that the inequalities*

(i) *hS*(*wi*)+*hS*(*wi−*
1 ) *<h*(*wi*) *for i* =1*,...,N,* (ii) *|c₀w₀* + *c₁w₁* + *···*+ *cNwN|ν<* (*H*(*w₀*)*HS*(*w₀*) *N*+1 ) *−*1 *H* ˆ (**w**)*−δhold and no subsum* *of the ciwiinvolving c₀w₀ vanishes.*

We shall also need a result in the theory of *S*-unit equations, which is essentially a reformulation of a theorem of Evertse.

LEMMA 3. – *Let K,S,N be as above, and let* 0 *<d<*1*/*(*N* + *N²*)*. Then there exists a* *finite set Q ⊂ K* *∗* *such that, for all solutions* **w** =(*w₁,...,wN*) *∈* (*K* *∗* ) *N* *of the equation* *w₁* +*···*+ *wN*=0*satisfying hS*(*wi*)+*hS*(*wi−* 1 ) *<dh*(*wi*) *for i* =1*,...,N, there exist indices* 1 *r<s N, such that wr/ws∈ Q.*

*Proof. –* Without loss of generality we may assume that there is no proper nonempty vanishing subsum of the *wi*. In fact, we may otherwise consider just the *wi*appearing in a vanishing subsum, since all the assumptions plainly remain valid for this subset.

We enlarge *S* so that there exists a system Σ of integral ideals in *K*, representatives for the ideal classes, and made up of prime ideals in *S*. For every **w** as above, let *J* be the minimal integral ideal such that *Jw₁,...,JwN*are contained in *OS*.Let*I ∈* Σ be in the same class of *J* and let *λ ∈ K* be a generator for *I* *−*1

*J*. It is known that, multiplying if necessary *λ* by a unit, we
may assume that *h*(*λ*) *hS*(*w₁*)+*···*+ *hS*(*wN*)+*D*, where *D* depends only on the regulator of *K*. We put *xi*= *λwi*.The*xi*are *S*-integers satisfying the equation *x₁* + *···*+ *xN*=0.Also,we have ∑ ∑*N*∑ ∑*N*

|log |x||log |w|
|---|---|---|
|v∈S i=1|v/ ∈S|i=1|
||N i=1|S i−1|

*i* *|* *vNh*(*λ*) *−i|v*

∑ () *Nh*(*λ*)+ *h w* (*Nd*+*N²d*)*h*(**w**)+*ND.*

Put *δ* := *Nd*+ *N²d<*1. We apply the theorem of Evertse appearing at p. 91 of [7]. The assumptions for that theorem are verified, since in the notation of that theorem the vector (*x₁,...,xN*) is (exp(*ND*)*,δ,S*)-admissible and since we have remarked that we may assume that no proper subsum vanishes. We conclude that the projective point

### (x₁ :...: xN)=(w₁ :...: wN)

has finitely many possibilities, concluding the proof. ✷

Now to the proof of the theorem. We fix a positive integer *B*; later on we shall choose it to be large enough for our purposes. We consider the set of monomials **X** **i** such that *‖***i***‖ B* and *a***i** 1 *,...,***M***N*of them. Further, if =0.Welet*N***M***r*be the number = **X** we put **i**

of such monomials and choose a numbering *c* *r*:= *a***i**and we put *c₀* = *−*1. **M** For any given (large) positive integer *h*, we put (dropping the subscript *h* from the *w*’s)

### w₀ := f (xh),wj:= Mj(xh),j=1,2,...,N.

We go on by proving a *ν*-adic bound for the sum *c₀w₀* +*···*+ *cNwN*. Since *f* converges near the origin, we have a bound *|a***i***|νC₁ρ* *‖***i***‖*, where *C₁,ρ*are suitable positive real numbers. We also recall that √ *‖***x***h‖ν*tends to 0. We assume in the sequel that *h* is so large that 2*ρ ‖***x***h‖ν<* 1. Then we have

∑ () *‖***i***‖* (3.1) *|c₀w₀* +*···*+ *cNwN|νC₁ ρ‖***x***h‖νC₂‖***x***h‖* *B/* *ν* 2 *,* *‖***i***‖>B* ∑ *−‖***i***‖* where *C₂* = *C₁***i**2 (the sum being convergent). In order to apply Lemma 2 (for a suitable *δ*), we proceed to estimate the terms *H*(*w₀*), *HS*(*w₀*) and *H*ˆ (**w**). We shall use assumption (2) of Theorem 1, saying that *H*ˆ (**x***h*) is bounded above by positive powers of *‖***x***h‖* *−* *ν* 1. We fix =1*/BN²* and put *δ* =(*N* +3). For the rest of the proof, *C₃,C₄,...* will denote positive numbers independent of *B* or *h*. First, by assumption (4) (and (2)), we have for large *h*

*H* *−*1 (*w₀*) *‖***x***h‖* *C* *ν* 3 *.*

By assumption (3), we have (for large *h*)

*HS* *−*1 (*w₀*) *‖***x***h‖* *ϵν* *.*

Finally, by (4) (and (2)), we get, recalling that **w** =(*w₀,w₁,...,wN*),

*H* ˆ*−*1(**w**) *‖***x** *h‖* *C* *ν* 4 *BN* *.*

### Combining all these estimates, we obtain

( *N*+1 ) *−*1 *−δ C*3+(*N*+1)*ϵ*+*C*4*BNδ* *H*(*w₀*)*HS*(*w₀*) *H*ˆ (**w**) *‖***x***h‖ν.*

Recalling our choices of *δ* and, we find that the exponent of *‖***x***h‖ν*in the last inequality is bounded above by a number *C₅* independent of *B* or *h*. Therefore, in view of Eq. (3.1), the assumption (ii) for the above lemma (with the present choice of and *δ*) is verified for all large *h*, provided *B* has been chosen larger than 2*C₅*. Also, assumption (i) of the lemma (with the present choice of) is verified for all large *h*.In fact, take any monomial *w* in **x***h*, which we write as *w* = *x* *a* *h* 1 1 *···x* *a* *hn* *n*, with *ai*0.Wehave

∏ ∑ *a* *i* *|w|ν*= *|xhi|* *a* *ν* *i* *‖***x***h‖ν* *i* *.* *i*

It follows from Liouville inequality and from the fact that *H*ˆ (**x***h*) *‖***x***h‖* *−* *ν C* 6that

∑ ∑ *−*1 *−* *i* *a* *i* ˆ (*C*6 *ai* *H*(*w*) *|w|ν‖***x***h‖νH* **x***h*)*i.*

*−*1 ∑ *−*1 Now, observe that ∑ *hS*(*w*)+*hS*(*w*) *i* *ai*(*hS*(*xhi*)+*hS*(*x* *hi* )). By our assumptions the right side is o(*iaih*(*xhi*)). In turn, this quantity is o(*h*(*w*)), in view of the previous lower bound for *H*(*w*). We conclude that, for all large *h*, a suitable subsum of the *cjwj*involving *c₀w₀* vanishes. Since there are only finitely many subsums to consider, we may assume in the sequel that the same subsum occurs for all *h*. Let *P* (**X**) be the polynomial corresponding to such a subsum; namely,

∑ *P* (**X**)= *cj***M***j*(**X**) *j∈J*

for some *J ⊂{*1*,...,N}*. Then, putting *g*(**X**):=*f* (**X**)*− P*(**X**) we have that

∑ *g*(**x***h*)=*f* (**x***h*)*− P*(**x***h*)=*−c₀w₀ − cjwj*=0 *j∈J*

for large *h*. The theorem will then follow immediately by applying the following proposition (which may have some independent interest) to the power series *g*(**X**). ∑ **i** PROPOSITION 3. – *Let f*(**X**)=**i***a***iX** *be a power series with algebraic coefficients in* **C***ν* *converging in a neighborhood of the origin in* **C** *n*
*ν. Let S and* **x***h*=(*xh*1*,...,xhn*)(*h* =1*,*2*,...*)

*be a sequence satisfying* (1)*,* (2) *of Theorem* 1*. Assume that for every fixed positive B, we have* ∣ ∣ ( *B* ) ∣ *f* (**x***h*)∣ =O *‖***x***h‖ν.* *ν*

*Then all but finitely many of the elements* **x***hlie in the union of finitely many cosets* **u₁***H₁,...,***u***rHron which f vanishes.* *Moreover the tori H₁,...,Hrmay be chosen to depend only on f and not on the sequence* *{***x***h}.*

In particular, *f* (**x***h*) is forced to be eventually 0.

*Proof of proposition. –* The idea of the proof is roughly as follows. Using Lemmas 2, 3, one can show that if *f* is not identically zero, then the set *{***x***h}* may be split in a finite union of sets, each set being contained in a proper coset passing through 0. Then one can argue with the restriction of *f* to each coset, iterating the method whenever *f* does not vanish identically on the coset. At each step the dimension of the relevant coset decreases, so we eventually end up with the union of finitely many cosets, on which *f* vanishes, containing our original sequence. Actually, the proof may be shortened and one can just deal with the final step. This motivates the following definition: *We say that a coset* **u***H is minimal with respect to a set {***z***h}h∈***N***⊂* **u***H if there do not exist* ⋃*r* *proper sub-cosets* **u₁***H₁,...,***u***rHr⊂* **u***H such that {***z***h}h∈***N***is contained ini*=1**u***iHi.* For dimensional reasons, it is clear that the set *{***x***h}* may be partitioned in a finite number of sets *Yj*, *j* =1*,...,s*, contained respectively in cosets **v***jHj*passing through 0 and minimal with respect to *Yj*. (Possibly **G** *n* *m*is already minimal with respect to *{***x***h}*.) Plainly, if a single **x***h∈* **v***jH*, then we may choose **v***j*= **x***h*. Therefore, without loss of generality, we may assume that all the involved **v***j*are defined over *K*. To prove the proposition, it thus suffices to prove that *if a coset* **u***H is minimal with respect to* *an infinite subsequence of {***x***h}, then f vanishes on* **u***H*. We proceed to prove this claim. To save notation, we may assume that **u***H* is minimal with respect to *{***x***h}* and, as we have just remarked, we may choose **u** *∈* **G** *n* *m*(*K*). We begin to choose a normal form for ∑ *f* (**uX**) with respect to ∑ *H*, in the sense of Definition 3. Namely, if *f* (**X**)=**i***a***iX** **i**, we write *g*(**X**)=*CaC*(**u**)**X***C*, where *C* runs through the classes of monomials with respect to *H*,the**X***C*are a set of representative monomials for the equivalence classes and ∑ *aC*(**u**)= *a***iu** **i** *.* **Xi***∈C*

This function *g*(**X**) converges *ν*-adically near the origin and verifies *g*(**x**)=*f* (**ux**) for **x** *∈ H*, **x** near the origin. We put **y***h*:= **u** *−*1 **x***h*, noting at once that the **y***h*verify (1) and (2) of Theorem 1. Also, we have *g*(**y***h*)=*f* (**x***h*) (both series converge for large *h*), whence in particular, for all positive *B* we have ∣ ∣ ( *B* ) ∣ *g*(**y***h*)∣ =O *‖***y***h‖ν.* *ν* The proof now runs quite similarly to what we have already seen, and we shall be a little more sketchy. As before, we fix a sufficiently large positive integer *B*. We consider the set of monomials **X***C*of partial degrees *B* and such that *aC*(**u**) =0.Ifthis set is empty, then *f* vanishes on **u***H* and we are done. We then let0*,...,***M***N*of them. Further, if *N* +1*>* 0**M**be the number of*r*= **X***C*we put such monomials and choose a numbering *c* *r*:= *aC*(**u**). **M**

For any given (large) positive integer *h*, we put (dropping the subscript *h*)

*wj*:= **M***j*(**y***h*)*,j*=0*,*1*,...,N.*

We go on by proving a *ν*-adic bound for the sum *c₀w₀* +*···*+ *cNwN*. Since *g* converges near the origin, we have a bound *|aC*(**u**)*|νA₁ρ* deg**X***C*, where *A₁,ρ*are suitable positive real numbers. For large enough *h*,wehave

∣ ∣ ∑ ()*‖***i***‖* *B/*2 (3.2) *|c₀w₀* +*···*+ *cNwN|ν*∣*g*(**y***h*)∣ *ν* +*A₁ ρ‖***y***h‖νA₂‖***y***h‖ν,* *‖***i***‖>B*

for a suitable *A₂* independent of *h*. (For the last inequality we have used that *g*(**y***h*) is small.) We shall now apply Lemma 2, estimating the various involved heights. In the present application, it will be noted that *w₀* has not a special role, since it is automatically an almost *S*-unit (rather than an almost *S*-integer). We fix =1*/BN²* and put *δ* =(*N* +3). For the rest of the proof, *A₃,A₄,...* will denote positive numbers independent of *B* or *h*. For large *h* we have, by (2) in the statement of Theorem 1 (and of the present proposition),

*H* *−*1 (*w₀*) *‖***y***h‖* *A* *ν* 3

and by (1) of Theorem 1 (again for large *h*)

*HS* *−*1 (*w₀*) *‖***y***h‖* *ϵν* *.*

Further, we get by (2), recalling that **w** =(*w₀,w₁,...,wN*),

*H* ˆ*−*1(**w**) *‖***y** *h‖* *A* *ν* 4 *BN* *.*

### Combining all these estimates, we obtain

( *N*+1 ) *−*1 *−δ A*3+(*N*+1)*ϵ*+*A*4*BNδ* *H*(*w₀*)*HS*(*w₀*) *H*ˆ (**w**) *‖***y***h‖ν.*

Recalling our choices of *δ* and, we find that the exponent of *‖***y***h‖ν*in the last inequality is bounded above by a number *A₅* independent of *B* or *h*. Therefore, in view of Eq. (3.2), the assumption (ii) for Lemma 2 (with the present choice of and *δ*) is verified for all large *h*, provided *B* has been chosen larger than 2*A₅*. Also, assumption (i) of the lemma (with the present choice of) is verified for all large *h*:this is in fact an immediate consequence of assumption (1) of Theorem 1. We conclude that for all large *h*, a suitable subsum of the *cjwj*vanishes. Since there are only finitely many subsums to consider, we may assume in the sequel that the same subsum occurs for all *h*. Write the vanishing subsum in the form *ci*1*wi*1+ *···*+ *cikwik*=0. We apply the lemma of Evertse (i.e. Lemma 3) to this equation, writing *N* in place of *k* and **w** =(*ci*1*wi*1*,...,cikwik*). The assumptions are certainly verified for large *h*, e.g. by choosing *d* =1*/*2(*N* +*N²*). In our original notation, we conclude that there exist a finite set *Q* and indices *r, s*, with 0 *r<s N*, such that *crwr/csws∈ Q*. For any fixed choice of *r<s*and of *q ∈ Q*, the equation **M***r*(**y**)*/***M***s*(**y**)=*qcs/cr*defines in *H* a proper sub-coset of *H*. In fact, note that the relevant monomials are pairwise inequivalent modulo *H*.

Since *wj*equals **M***j*(**y***h*), we have proved that the sequence *{***y***h}* is contained in a finite union of proper sub-cosets of *H*, whence *{xh}* is contained in a finite union of proper sub-cosets of **u***H*. This contradicts the minimality of **u***H* with respect to *{***x***h}* and concludes the proof of the first part of the proposition (which suffices to imply Theorem 1). To prove the proposition completely, we note that, enlarging the cosets if necessary, we may assume that they are maximal for *f* in the sense of Definition 4. Now it suffices to apply Theorem 2. ✷

### 4. Proof of remaining statements

*Proof of corollary. –* Since *OS* *∗* is finitely generated we may write *x₁* = *z* *d* *ξ* where *z ∈OS* *∗* and where *ξ ∈OS* *∗* has finitely many possibilities; hence in what follows we assume that *ξ* is fixed. Writing *xiz* *d* in place of *xi*we easily see that it suffices to prove the conclusion assuming that *x₁* = *ξ* is fixed. Note that this substitution leaves condition (i) unchanged. *√* We shall apply Theorem 1 with *f* (**X**)= *d* *ξ* +*X₂* +*···*+ *Xn*, as a Taylor series at the point *ξ*, for some given determination of the *d*th root of *ξ*. Note that for any of the points (*x₂,...,xn*) in question, the value of *f* is in *OS*, for a suitable determination of the *d*th root of *ξ* (because then the value coincides with *y***x**). We may assume that the same determination holds for all of the points. Conditions (1), (3), (4) of Theorem 1 are automatically verified. Also, condition (2) follows from the present condition (i). Let then **u***H* be one of the finitely many translates in the conclusion of Theorem 1, whose union contains all the points (*x₂,...,xn*); note that here we are working in **G** *n* *m−* 1. Then *f* (**X**)=*P* (**X**) on **u***H*, where *P ∈ K*[*X₂,...,Xn*]. Because of the definition of *f*, this means that on **u***H* the identity *P* *d* (*X₂,...,Xn*)=*ξ* +*X₂* +*···*+ *Xn*holds. (Recall that the “restriction” is interpreted formally.) To read the identity in terms of the original coordinates, replace now *Xj*by *Xjξ/X₁*. The coset **u***H* becomes a coset **u** *′* *H* *′* in **G** *n* *m*;if**u***H* contains (*x₂,...,xn*) then **u** *′* *H* *′* contains (*x₁,...,xn*). Also, multiplying the identity by *X₁* we get () *−*1 *d*<u>X₂ξ Xnξ</u> *X₁* +*···*+ *Xn*= *ξ X₁P,...,,* *X₁ X₁*

valid on **u** *′* *H* *′*. This proves the corollary. ✷

*Proof of Theorem* 3*.–*It is immediately seen that this follows from Proposition 3. In fact, assumption (1) of Theorem 1 is automatic, because we are dealing with *S*-unit points. Assumption (2) appears in the statement, and finally the growth condition of *f* (**x***h*) is also implied by the vanishing of these numbers, which is assumed in Theorem 3. Now, the conclusion of Proposition 3 yields the conclusion of Theorem 3, since the finitely many exceptions may be viewed as translates of the trivial 0-dimensional torus. ✷

REFERENCES

[1] BOMBIERI E., ZANNIER U., Algebraic points on subvarieties of **G** *n* *m*, *Internat. Math. Res. Notices* **7** (1995) 333–347. [2] BOMBIERI E., ZANNIER U., Heights of algebraic points on subvarieties of abelian varieties, *Ann.* *Scuola Norm Sup. Pisa Cl. Sci.* **XXIII** (4) (1996) 4. [3] CORVAJA P., ZANNIER U., Some new applications of the subspace theorem, *Compositio Math.* **131** (2002) 319–340.

[4] CORVAJA P., ZANNIER U., On the diophantine equation *f* (*a* *m* *,y*)=*b* *n*, *Acta Arith.* **94** (1) (2000) 25–40. [5] LAURENT M., Équations diophantiennes exponentielles, *Inv. Math.***78** (1984) 299–327. [6] MASSER D., A vanishing theorem for power series, *Inv. Math.***67** (1982) 275–296. [7] NISHIOKA K., Algebraic independence by Mahler’s method and *S*-unit equations, *Compositio Math.***92** (1994) 87–110. [8] SCHMIDT W.M., Heights of points on subvarieties of **G** *n* *m*, in: David S. (Ed.), *Number Theory 1993–* *1994*, Cambridge Univ. Press, LMS, 1996, pp. 199–213. [9] ZANNIER U., Some Applications of Diophantine Approximation to Diophantine Equations, Editrice Forum, Udine, 2003.

(Manuscrit reçu le 11 décembre 2003; accepté le 21 septembre 2004.)

Pietro CORVAJA Dip. di Matematica e Informatica, Via delle Scienze, 33100 Udine, Italy E-mail: corvaja@dimi.uniud.it

Umberto ZANNIER Scuola Normale Superiore, Piazza dei Cavalieri, 7, 56100 Pisa, Italy E-mail: u.zannier@sns.it
