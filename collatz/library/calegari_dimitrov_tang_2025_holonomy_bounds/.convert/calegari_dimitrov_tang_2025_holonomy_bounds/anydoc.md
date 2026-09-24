∗

## Arithmetic holonomy bounds and effective Diophantine approximation

### Frank Calegari

†

###, Vesselin Dimitrov

‡

###, and Yunqing Tang

§

Abstract.In this paper, we explore several threads arising from our recent joint work on arithmetic holonomy bounds, which were originally devised to prove new irrationality results based on the method of Apéry limits. We propose a new method to address effective Diophantine approximation on the projective line and the multiplicative group. This method, and all our other results in the paper, emerged from quantifying our holonomy bounds in a way that directly yields effective measures of irrationality and linear independence. Applying these to a dihedral algebraic construction, we derive good effective irrationality measures for high order roots of an algebraic number, in an approach that might be considered a multivalent continuation of the classical hypergeometric method of Thue, Siegel, and Baker. A well-known Dirichlet approximation argument of Bombieri allows one to derive from this the classical effective Diophantine theorems, hitherto only approachable by Baker’s linear forms in logarithms or by Bombieri’s equivariant Thue–Siegel method. These include the algorithmic resolution of the two-variable *S*-unit equation, the Thue–Mahler equation, and the hyperelliptic and superelliptic equations, as well as the Baker–Feldman effective power sharpening of Liouville’s theorem. We also give some other applications, including irrationality measures for the classical*L*(2*,χ−*3)and the2-adic*ζ*(5), and a new proof of the transcendence of*π*. Due to space limitations, a full development of these ideas will be deferred to future work.

1 Effective Diophantine approximation onG*m*.Denote by*h*:G*m*(Q)*→*[0*,∞*)the canonical logarithmic absolute Weil height on the multiplicative group of the field of algebraic numbers, and by*H*:= exp(*h*) its exponentiated (“multiplicative”) version. We refer to Bombieri and Gubler’s book [23, § 1.5.7] for the definitions and basic properties of these notions, and in particular [23, § 1.4.3] for the normalization*|·|v*we will be using of the absolute value in the place*v∈MK* of a number field*K*. These are the normalizations (see also subsection 1.1) P such that, withlog +

(*t*) := max (0*,*log*|t|*)and*α∈* Qis arbitrary, we have*h*(*α*) =*v∈MK*log
+ *|α|v*independently of a choice of number field*K*containing*α*. A landmark theorem in Diophantine analysis takes on the following minimalistic but structurally robust form.

#### Theorem1.1.Consider the following data:

•*a number fieldK;*

•*a placevofK;*

•*a finitely generated subgroup*Γ*< K* *×* *of the multiplicative group*G*m*(*K*) =*K* *×* *;*

#### •a positive numberε >0.

*From these data, one can extract an effectively computable functionC*(*K,v,*Γ*,ε*)*∈*R*, for which the following*

# arXiv:2510.04156v1 [math.NT] 5 Oct 2025

*Diophantine boundedness property takes place: For everyA∈K, all solutionsγ∈*Γ*of the Diophantine inequality* *×*

(1.1)*|*1*−Aγ|v≤H*(*γ*) *−ε*

#### satisfy the effective height bound

#### (1.2)h(γ)≤C(K,v,Γ,ε) (1 +h(A)).

∗ 2020 Mathematics Subject Classification. 11J68, 11J72 † The University of Chicago, 5734 S University Ave, Chicago, IL 60637, USA. Supported in part by NSF Grants DMS-2001097 and DMS-2450123. (fcale@math.uchicago.edu) ‡ Department of Mathematics, California Institute of Technology, Pasadena, CA 91125, USA. (dimitrov@caltech.edu) § Department of Mathematics, University of California, Berkeley, Evans Hall, Berkeley, CA 94720, USA. Supported in part by NSF Grant DMS-2231958 and a Sloan Research Fellowship. (yunqing.tang@berkeley.edu).

Copyright©2026 by SIAM Unauthorized reproduction of this article is prohibited

One goal of this paper is to outline a new proof of Theorem 1.1. We begin, however, with an abridged history. Theorem 1.1 was first proved by Alan Baker [7] in the Archimedean case (enhancing his original method for lower bounds on linear forms in logarithms in many variables through ideas of Stark and Feldman), and Kunrui Yu [65] in the nonarchimedean case. The effectivity clause is the important one—it is the feature allowing for an algorithmic output of all solutions to many Diophantine equations and inequalities (in the spirit of Hilbert’s Tenth Problem). In contrast, the mere existence of some*C*(*K,v,*Γ*,ε*)*∈*Rfollows easily from Roth’s (or indeed from Siegel’s) ineffective Diophantine exponent of an arbitrary algebraic number, as Gelfond observed based on Siegel’s argument with collecting coset representatives under a high degree isogeny[*r*] :G*m→*G*m*. (See, for example, [62, Theorem 1.9] for how the*A*= 1case follows ineffectively from Roth’s theorem. The general argument for*A∈K* *×* is similar and implicit in this reduction scheme, see also section 4 below.) By a standard and easy argument (see [23, § 5.4.3]), the special case*A*= 1of Theorem 1.1 (formulated as Theorem 5.4.1 in [23]) provides an effective height bound on the general*S*-unit equation*x*+*y*= 1in two variables, to be solved in the group of*S*-units*x,y∈OK,S* *×* in a number field*K*, with*S⊂MK* signifying an arbitrary finite set of places that contains all Archimedean places, namely:

*×*<u>1</u> (1.3)*h*(*x*) +*h*(*y*)*≤*log 16 + 2 max *C K,v,OK,S,.* *v∈S* 2*|S|*

In turn, by the classical arguments of Siegel and Mahler (see [23, § 5.3] or [42, § 9.6]), an effective height bound (1.3) leads in theory to an algorithmic resolution of the general Thue–Mahler*F*(*x,y*)*∈ OK,S* *×* and superelliptic *y* *m* =*f*(*x*)equations in*S*-integers*x,y∈ OK,S*, and more broadly to compute the set of integral points on various other (although far from all) affine algebraic curves. Here,*F*(*x,y*)*∈K*[*x,y*]is an arbitrary homogeneous form and*f*(*x*)*∈K*[*x*]is an arbitrary polynomial. Furthermore, the linear dependence in Equation (1.2) on the parameter*h*(*A*), which in the Archimedean case is formulated and proved as Baker’s Theorem 1.10 in [30, §§ 1, 4, 11, E], also allows one (via the Thue equation, see [30, §§ 4.3, 4.4]) to derive a form of the Baker–Feldman theorem [43] on the effective improvement*µ*eff(*α*)*≤*deg*α−ϵ*(Q(*α*))of Liouville’s Diophantine exponent*d*= deg*α* for an arbitrary algebraic number of a degree*d≥*3. The best (known) dependence

Y *t* (1.4)*C*(*K,v,*Γ*,ε*)*≪*[*K*:Q]*,v,ε,t*(1 +*h*(*ξi*)) *i*=1

on the heights of a set of generators*ξ₁,...,ξt*ofΓ(apart from an absolute numerical coefficient involved, which however is frequently quite important in practical applications) comes from Baker’s theory of linear forms in logarithms in many variables, cf. [9] or [61, 62] in the Archimedean case, and [66, 67, 68] in the nonarchimedean case. Note that the ultimate Baker–Wüstholz dependency in the form (1.4) eliminates the special role of the coset*A*Γ, and*A*= 1is no longer any loss of generality in this formulation. The form (1.4) has no reason to have any finality; the most optimistic folklore conjecture closely related to*abc*speculates that the product in (1.4) should get replaced by a sum. For simplicity of the exposition, we shall hence stick to the minimalistic essential form of Theorem 1.1, including the distinguished coset parameter*A*in the shape of Baker’s*Sharpening II*[7], and we abstain from pursuing here the refinement to the form (1.4). A number of different and easier proofs [16, 29], [30, § 4.1], [62, Corollary 10.18] of Theorem 1.1 were obtained using Bombieri’s geometry of numbers argument. The most rudimentary form of Bombieri’s idea [30, Lemma 4.2] goes back to an observation of Stark [58, page 262] which we will use ourselves in section 4. This argument only requires relatively simpler-to-prove bounds [51, 52, 31] for two logarithms, and in particular it does not require the optimal (logarithmic) dependence on the variables of the linear form (or the exponents, as one frequently says). What they*do*require, however, is that they come with Waldschmidt’s optimal range of uniformity in the arguments (inputs) of the logarithms. (This feature was first introduced in [61,*parameterMon page 179*], see also [62,*Theorem 9.1 (ii) with the modified parameterB*].) Once the reduction to softer bounds on linear forms in two logarithms (given Waldschmidt’s uniformity feature) had been made, it opened up a second and more algebraic path to Theorem 1.1 independent from the analytic theory of linear forms in logarithms. This was carried out by Bombieri in the 1990s, grounded in a Galois equivariant form of the Thue–Siegel principle found by Bombieri, van der Poorten, and Vaaler [18, 24]. A general and completely explicit bound (1.2), which for large enough*h*(*A*)is also of the Baker–Wüstholz form (1.4) (although with an inferior dependence on the implicit parameters[*K*:Q]*,v,ε*, and*t*= rank (Γ)), can be found in

Bombieri [17] in the Archimedean case, and Bombieri–Cohen [21] and [22] in the nonarchimedean case. Bombieri’s original work [17] was founded upon Viola’s geometric form [60] of Dyson’s nonvanishing lemma, whereupon the introduction of an extrapolation parameter thereafter in [21, 22] denoted “*M*” led in [21] (worked out in detail only in the nonarchimedean case) to a logarithmically improved implicit coefficient in the final estimate of the form (1.4). Finally in [22] the appeal to Viola’s theorem was bypassed and replaced by an elementary Wronskian argument, and the final implicit coefficient in the form (1.4) (once again for*h*(*A*)*≫*[*K*:Q]*,v,ε,t*1, and worked out there in the nonarchimedean case) was improved some further. Ultimately, both the Baker–Waldschmidt and the Thue–Siegel (Bombieri) paths to Theorem 1.1 (the only known proofs) remain fairly complicated, and there is no easy path known to such a theorem, even in the special case*A*= 1. This is despite the central role of Theorem 1.1 in modern Diophantine analysis, and after several decades of intensive research (see [30, 8, 10, 54] for a panorama of this subject, and to [19, 20, 39] for an introduction to the paradigm’s history and some speculation about its future in the light of the famous and elusive*abc*conjecture). In this paper, we give a new—and perhaps simpler—proof of Theorem 1.1 by applying our quantitative arithmetic holonomy bounds that we develop below. Explicit bounds will be given in a future paper as we continue to explore the potential of the method we outline here. Two longstanding unsolved problems in the area are to give an effective height bound on the multivariable*S*-unit equation, and to effectivize Thue’s p theorem for general algebraic numbers besides those of the binomial form *r* *a/b*.

1.1 Notation.As we already said in the introduction, all our conventions and notations for heights
and absolute values are the ones found in Bombieri and Gubler’s book [23]. We spell out, in particular, that *−* <u>[Kv:Qp] [</u> [ <u>Kv</u> *K*:Q] <u>:R]</u> *|·|v*is normalized so that*|p|v*=*p*[*K*:Q]if*v|p*, and*|x|v*=*|x|∞*for*v| ∞*and*|·|∞*the Euclidean norm on*Kv⊂*<u>C</u>. We letD*v*(*R*)and D*v*(*R*)denote the open and closed unit discs of radius*R*inC*v*, andT*v*(*R*) =<u>∂</u>D*v*(*R*<u>)</u> :=*{|x|v*=*R}*; we sometimes omit the subscript when*v*=*∞*, and we also abridge D*v*:=D*v*(1), D*v*:= D*v*(1),T*v*:=T*v*(1). More generally, we follow the notation of [34]. We will use*c₀*,*c₁,...* to denote a sequence of effective constants readily computable in a constructive function of a datum indicated within (possibly empty) brackets. Similarly, the Vinogradov symbols*≪*,*≍*, and*≫*used without subscripts will imply absolute effective constants, and in general implicit constants that are effectively and straightforwardly computable in terms of the data listed in the subscript. The semantical meaning of every occurrence of those symbols is that effective implicit conditions can be written down for which the given statement holds.

2 Arithmetic holonomy bounds: a quantitative theory.

2.1 Holonomy bounds and irrationality.Let us recall the framework in [34, § 1.2, § 2] for proving the
irrationality of certain periods*η*. We start (typically) with*A*(*x*)*∈*ZJ*x*Kand*B*(*x*)*∈*QJ*x*Ksuch that*B*(*x*)*−ηA*(*x*) has larger convergence radius than both*A*(*x*)and*B*(*x*<u>)</u>as power series inRJ*x*K. By analogy with [59, 15], we call*η* an Apéry limit. We pick a holomorphic mapping*φ*: (D*,*0)*→*(C*,*0)such that*φ* *∗* (*B*(*x*)*−ηA*(*x*))is meromorphic onD*⊂* D. We then bound the largest number ofQ(*x*)-linearly independent power series*f₁,...,fm∈*QJ*x*Ksuch that the denominators of their coefficients have the same shape (or better) as those of*B*(*x*), and additionally that *φ* *∗* *f* *i*is meromorphic onDfor all*i*. If we assume for contradiction that*η∈*Q, then we can take some of these *f* *i* ’s to be*B*(*x*)*−ηA*(*x*)and its derivatives, but there may exist (unconditionally) additional such functions. Our holonomy bound (see Theorem 2.1 below) provides an upper bound of*m*in terms of*φ*and denominator types when*|φ* *′*

(0)*|*is sufficiently large comparing to the denominators. We deduce that*η /∈*Qprecisely when we find
more functions*fi*(including*B*(*x*)*−ηA*(*x*)and its derivatives) than the upper bound provided by the following theorem proved in [34, Theorem 2.5.1].

Theorem2.1.*Consider two positive integersm,r∈*N*>*0*and anm×rrectangular array of nonnegative real* *numbers*b:= *bi,j* 1*≤i≤m,*1*≤j≤r* *,all of whose columns have the form*0 =*b₁,j*=*···*=*buj,j< buj*+1*,j*=*···*= *b*
*m,j*=: *bj,∀j*= 1*,...,r,for someuj∈{*0*,*1*,...,m}depending on the column. Letσi*:=*bi,*1+*...*+*bi,r, i*=
X *m*X*r* <u>1 1</u>2 1*,...,mbe thei-th row sum, and defineτ*(b) := 2 (2*i−*1)*σi*=*σm−* 2 *ujbj∈*[0*,σm*]*.* *m* *i*=1 *m* *j*=1 *Consider a holomorphic mappingφ*: (D*,*0)*→*(C*,*0)*as above with derivative (conformal size) satisfying the* *condition*log*|φ* *′*

(0)*|> τ*(b)*. Suppose there exists anm-tuplef₁,...,fm∈*QJ*x*K*of*Q(*x*)*-linearly independent*

*formal functions with denominator types of the form*

X *∞* *x* *n* (2.1)*fi*(*x*) = *ai,n, ai,n∈*Z*,* *n*=0
[1*,...,bi,*1*·n*]*···*[1*,...,bi,r·n*]

*such thatfi*(*φ*(*z*))*∈*CJ*z*K*is the germ of a meromorphic function on|z|<*1*for alli*= 1*,...,m; assume that all* *f* *iare holonomic. Then* RR T2 log*|φ*(*z*)*−φ*(*w*)*|µ*Haar(*z*)*µ*Haar(*w*) (2.2)*m≤* *′* *.* log*|φ* (0)*|−τ*(b)

Let *⃗b*:= (*b₁,...,br*)and*V*(*φ,⃗b*)denote theQ(*x*)-span of power series*f*where*φ* *∗* *f*is meromorphic onDand

X *∞* *x* *n* (2.3)*f*(*x*) = *an, an∈*Z*.* *n*=0
[1*,...,b₁ ·n*]*···*[1*,...,br·n*]

*′* P*r* Whenlog*|φ* (0)*|>j*=1*bj*, Theorem 2.1 provides an upper bound ofdimQ(*x*)*V*(*φ,⃗b*).

*Remark*2.2.In [34, §§ 6–8], we allow more general denominators of*fi*, and we have various improvements and alternative bounds. For the rest of this section, we will discuss upper bounds on the irrationality measure of *η*and use the bound (2.2) as a showcase. We hope it will be clear to the reader how the proof idea of Theorem 2.6 can be used to refine all our qualitative holonomy bounds in [34, §§ 6–8] to include an irrationality measure. By the same token, simpler proofs of the bounds needed for the application to Theorem 1.1 can be more directly obtained with the Perelli–Zannier dynamic box principle technique that we explain in [34, Appendix B].

2.2 Irrationality measures.We recall the definition of irrationality measure. Definition2.3.*Letvbe a place of*Q*. The irrationality exponent/measure ofη∈*Q*v*∖Q*, denoted byµ*(*η*)*, is*
<u>p 1</u> *the supremum of the set of numbersκsuch that*0*< η− <* *κ* *is satisfied by infinitely many*(*p,q*)*∈*Z*×*Z*>*0*.* *q* *v* *q*

In other words, for*κ > µ*(*η*), the above inequality only has finitely many solutions(*p,q*)as above; thus there <u>p C</u> exists a constant*C*=*C*(*η,κ*)*∈*R*>*0such that for all(*p,q*)*∈*Z*×*Z*>*0, we have *η− >* *κ*. When*η*is *q* *v* *q* algebraic of degree*d≥*2, Liouville’s theorem [54, ch. 1 § 1.6] gives*κ*=*d*with an effective constant*C*, and in this case there is a distinction to be made between Definition 2.3 (which, by Roth’s theorem, reads*µ*(*η*) = 2 whenever2*≤*[Q(*η*) :Q]*<∞*), and exponents*κ*for which an explicit*C*(*η,κ*)can be provided. The infimum of the latter*κ*, though this not a mathematical definition, is commonly denoted*µ*eff(*η*), and it is the notion featured in all our theorems in this paper (see Theorem 2.7). We denote by*µ*eff*,K,v*(*η*)the straightforward generalization over a number field*K*and place*v∈MK* for*v*-adic*K*-rational approximations to an*η∈Kv*∖*K*. Theorem 2.1 extends to a quantitative refinement that includes an explicit upper bound on the irrationality measure*µ*(*η*)for an Apéry limit*η∈*R∖Qas considered in subsection 2.1; for concreteness we formulate our next proposition for the case of the Archimedean place ofQ. Let*V*(*φ, ⃗b,η*)denote theR(*x*)-span of power series *g∈*RJ*x*Kof form*g*(*x*) =*B*(*x*)*−ηA*(*x*)such that*φ* *∗* *g*is meromorphic onDand*A*(*x*)*,B*(*x*)satisfy (2.3). P*r* Proposition2.4.*Fixφ*: (D*,*0)*→*(C*,*0)*and a denominator type ⃗bwith|φ* *′*

(0)*|> ej*=1
*b* *j* *. Let*

#### m= dimR(x)V(φ,⃗b,η)≥dimQ(x)V(φ,⃗b) =γ·m, γ∈Q∩(0,1].

*Takeρ∈*(0*,*1]*so that there exists a basis{gi*=*Bi−ηAi}ofV*(*φ,⃗b,η*)*whereφ* *∗* *Aiandφ* *∗* *Biboth individually* *converge on|z|< ρ. Consider*b*as in Theorem*2.1*such thatAi,Bisatisfy*(2.1)*. Assume that allgiare* *holonomic. Then* RR <u>T2</u> <u>log|φ(z)−φ(w)|µHaar(z)µHaar(w)</u> (2.4)*m≤* *′ −*1 *−*2 <u>1</u> *,* log*|φ* (0)*|−τ*(b)*−*(1*−γ*) (2*µ*(*η*) *−*(1*−γ*)*µ*(*η*)) log *ρ*

#### conditionally on the positive denominator.

If we set*µ*(*η*)*→∞*in (2.4), we recover (2.2). In particular, every qualitative irrationality proof by the holonomy bounds method of Theorem 2.1 automatically refines via (2.4) to an explicit measure of irrationality. It must be said, however, that in this form of the result, the extra coefficient2of*µ*(*η*) *−*1 in (2.4) means that, when the*usual* Apéry limit works, Proposition 2.4 does*not*recover the most basic standard bound on the irrationality measure. It remains an open problem to give an*ε*-improvement over the usual irrationality measure in every single case.

*Remark*2.5.Consider the general denominator type as in [34, Thm 6.0.2 and 7.0.1], i.e.,*Ai,Bi*are of the form X *∞* <u>x</u> *n* *ai,*0+ *ai,n* *e* *i* *, ai,n∈*Z*,* *n*=1
*n* [1*,...,bi,*1*·n*]*···*[1*,...,bi,r·n*]

wheree= (*e₁,...,em*)*∈*N *m*. Define*τ* *♯*

(e)as in [34, §6]. Then we have the following bound on*µ*(*η*):
RR <u>T2</u> <u>log|φ(z)−φ(w)|µHaar(z)µHaar(w)</u> (2.5)*m≤* *′ ♯ −*1 *−*2 <u>1</u> *.* log*|φ* (0)*|−τ*(b)*−τ* (e)*−*(1*−γ*) (2*µ*(*η*) *−*(1*−γ*)*µ*(*η*)) log *ρ*

Proposition 2.4 is a special case, with*K*=Qand*S*=*{v}*a singleton, of Theorem 2.6 below. For our more general setup, we consider a number field*K*together with a finite subset*S⊂MK* of its places, whereby *K*-rational approximations (sometimes restricted to be from a subfield of*K*) are to be made simultaneously in all places from*S*. We organize the targets of the approximation into a “soft” collection*η*= (*ηu*)*u∈S*of local elements *η* *u∈Ku*, which in theory do not have to be related, but in practice always have some sort of structural connection, although not always by a rule as simple as to take the*u*-embedding of an underlying element*η∈K*. One central example of this, which in a Kummer equivariant form occurs within the proofs of Propositions 3.3 and 3.4, is similar to the equivariant setup [18, page 75] of Bombieri, van der Poorten, and Vaaler: the approximants*β*are to be drawn from a subfield*F⊂K*, with*K/F*being Galois and the set*S⊂MK* beingGal(*K/F*)-stable, and the assignment*u*⇝*ηu*transforms according to a given projective representation*π*: Gal(*K/F*)*→*PGL₂(*F*). Following the framework of André [2, § VIII] but now combined with axiomatics of Apéry limits, we consider a collection(*φv*)*v∈MK*of analytic functions on an unspecified open neighborhood of D*v*, with*φv*(*z*) =*z*for all but finitely many*v*; and a collection(*ρu*)*u∈S*of radii*ρu∈*(0*,*1]. These data are to be used for imposing and controlling convergence properties of the formal functions in the Apéry limits method. Though one may consider more general linear independence settings, the focus here on single Apéry limits, but used in a power system *{*1*,H,...,H* *k* *}*, compels us to consider only the powers*η* *j* := (*ηu* *j* ) *u∈S*of the original Apéry limit, along with the implied*K*-rational approximations*β* *j*. We define*V*(*{φ* P *v* *},{ρu},⃗b,η,ν*)to be the formal¹ *K*(*η,x*)-linear span of *ν j* all formal power series*g∈K*(*η*)J*x*Kof the form*g*(*x*) =*j*=0*η Aj*(*x*)such that:

1.For all*u∈S*,*φ*
*∗* *ug∈M*(D*u*)is meromorphic onD*u*, and every individual*φ* *∗* *uAj*is convergent on*|z|u< ρu*.

2.For all*v∈MK* ∖*S*, every individual*φ*
*∗* *v* *Aj*is meromorphic onD*v*.

*′* P*∞* <u>x</u>*n*<u>O</u> <u>K,S′</u>

3.There exists a finite subset*S ⊂MK* for which*A₀,...,Aν∈n*=0 [1
*,...,b*1*·n*]*···*[1*,...,br·n*]
.

Theorem2.6.*Given*(*φv*)*v∈MK,η*= (*ηu*)*u∈S,*(*ρu*)*u∈S∈*(0*,*1] *S* *as above, considerr,µ∈*N*and, for* *ν*= 0*,*1*,...,µ, a vector ⃗bν∈*[0*,∞*) *r* *, and a list of*holonomic*(overK*(*x*)*) elements*

*g* *ν,*1*,...,gν,mν∈V*(*{φv},{ρu},⃗bν,η,ν*)∖*V*(*{φv},{ρu},⃗bν,η,ν−*1)

*satisfying conditions (1)–(3) above. Assume the totality{gν,i}*0*≤ν≤µ,*1*≤i≤mνof thesem*=*m₀*+*...*+*mµholonomic* *functions to beK*(*η,x*)*-linearly independent, and order them in some arbitrary way. Consider for the chosen* *ordering a denominators cappingm×r-matrix*b*obeying the constraint spelled out in Theorem*2.1*, and having* *itsk-th row vector dominate entrywise the ⃗b-vector ⃗bνof thek-th functiongν,i.*

1 This we take to mean to consider in every realization*u∈S*the*Ku*(*x*)-linear span of the power series P *ν* *η* *u* *j* *Aj*(*x*)*∈Ku*J*x*K. *j*=0 A*K*(*η,x*)-linear dependence is defined to be a*K*(*η,x*)-linear form which evaluates to a*Ku*(*x*)-linear dependence simultaneously in all places*u∈S*.

*Consider a vector of exponentsκ*= (*κu*)*u∈S∈*R *S* *>*0*subjected to the inequalities:* P RR P <u>v∈MK,v|∞ T</u>2<u>vlog|φ</u>*v*<u>(z)−φ</u>*v*<u>(w)|µ</u>Haar<u>+v∈MK,v∤∞supz∈Tvlog|φ</u>*v*<u>(z)|</u>*v* *m >*P P *µ* 2 *,* P *′* P *−*1<u>(u∈Sκu −ν=0νmν/m)</u> *v∈MK*log*|φ* (0)*|v−τ*(b)*−u∈S*log*ρu*+P <u>κ</u>2<u>u</u> (2.6)*u∈S* log*ρ− u* 1 *−*1 P<u>κ</u>2 <u>v</u> log*ρ*<u>u v∈S</u> <u>logρ</u> *−*1 *κu≤* P P*µ* <u>v</u> *,∀u∈S.* *v∈Sκv−ν*=0*νmν/m*

*Then there exists a constantC∈*R*>*0*such that the following Diophantine property is in place:*

(2.7)*For allβ∈Kwith heighth*(*β*)*> C, there exists a placev∈Swhere|ηv−β|v≥H*(*β*) *−κv* *.*

*Remark*2.7.By Northcott’s theorem [23, Theorem 1.6.8], (2.7) is another way to say that all but finitely many*β∈K*have some*v*=*v*(*β*)where*|ηv−β|v≥H*(*β*) *−κv*. As in Theorem 1.1, the point of writing it this way is that*C*in our proof can readily be made explicit in terms of meromorphic presentations*φ* *∗* *ugν,i*=*Rν,i* *u* */Vν,i* *u* and *φ* *∗* *v* *Aν,i,j*=*Sν,i,j* *v* */Wν,i,j* *v* with*Vν,i* *v*

(0) =*Wν,i,j* *v*
(0) = 1along with the data *|ηu|u,κu,ρu*
*u∈S* ,b,supT *v* log*|Rν,i* *u* *|*, supT *v* log*|Vν,i* *u* *|*,supT *v* (*ρv*)log*|Sν,i,j* *u* *|*, andsupT *v* (*ρv*)log*|Wν,i,j* *u* *|*for all*u∈S*and*v∈MK* (extending*ρv*:= 1to *v∈MK* ∖*S*), in a linear dependence on those four suprema uniformly in terms of the Chudnovsky–Osgood functional bad approximability constant for the system*{Aν,i,j}*, as discussed in [34, § 3.2] and bounded explicitly by Chudnovsky’s [34, Theorem 3.2.10] in the case of a differentially closed system. P *Remark*2.8.Comparing to (2.2), the extra term subtracted off in the denominator of (2.6) is*u∈Sαu−* P2P 2 *−*1 P*µ*P*µ* *u∈Sκu−E /u∈Sκu/αu,*where*αu*P:= log*ρu*,*γν*:=*mν/m*with*ν*=0*γν*= 1,*E*:=*ν*=0*νγν∈*[0*,µ*]. The positivity of this term for the case*u∈Sκu> E*follows by the Cauchy–Schwarz inequality. In the proportionality regime*κu*:=*αuT*, the second condition in (2.6) is automatically fulfilled, and the subtracted P term reduces to2*/*(*ET*)*−*(*E/T*) 2 */*(*uαu*). This with*T→∞*is how Theorem 2.6 subsumes Theorem 2.1.

2.3 Proof of Theorem 2.6.We use the framework of Bost’s slopes method [25, §§4.1, 4.2]. Without loss
of generality upon permuting the columns ofb, the indices*ui*in the condition spelled out in Theorem 2.1 satisfy *u₁ ≤u₂ ≤...≤ur*. In our ordering, let us denote by*gi*the*i*-th function*{gν,j}*, and by*ν*(*i*)the index for which *g* *i∈V*(*{φv},{ρu},⃗b,η,ν*(*i*))∖*V*(*{φv},{ρu},⃗b,η,ν*(*i*)*−*1). We present the argument in its qualitative form: assume for contradiction that the constant*C*does not exist. This means there is some*ε >*0and an infinite sequence of*β∈K*with*H*(*β*)*→ ∞* along which *|ηu−β|u< H*(*β*) *−κu* +*ε* *,*simultaneously for all*u∈S*. (We shall let*ε→*0at the end of the proof.) Consider the following*OK*-module of rank*m*(*D*+ 1):

M*r* *u* M *h*+1 <u>1</u> *ED* := *yi·OK*[1*/x*]*≤D,* *i*=*u* +1
[1*,...,uh*+1*bh*+1*D*]*···*[1*,...,u b Dr r*]
*h*=0 *h*

where the orthogonal direct sum is in the category of Hermitian vector bundles overSpec*OK*: for*v*∤*∞*, the vectors*yi,yix* *−*1 *,...,yix* *−D* are equipped with the norm*∥yix* *k* *∥* *v*:= max(*|β|v,*1) *ν*(*i*) (maxT*v*log*|φv|v*) *k*. For*v|∞*, the Hermitian metric is defined (as in [34, §§ 7.3.1, 7.3.3]) for*s∈OK*[1*/x*]<u>≤</u>*D*by*∥yis∥v*:= max(*|β|v,*1) *ν*(*i*) *∥s∥*BC, where*∥·∥*BCsignifies the Bost–Charles metric [26, §§ 8.2-8.3]. We use *ED* to denote*ED* with this Hermitian metric. Approximately speaking, we will choose an optimizing*D*in linear proportion with*h*(*β*) = log*H*(*β*). This allows us to focus on*D→∞*asymptotic estimates as we will let*h*(*β*)*→∞*running along our sequence of counterexamples*β∈K*. It will be apparent from the local estimates that the argument is actually effective. By the arithmetic Hilbert–Samuel theorem and a theorem of Bost and Charles [26, Theorem 5.4.1 and Proposition 5.4.2], we have     <u>m</u> X ZZ X X *r* deg d *ED* =   log*|φ* *v*

(*z*)*−φv*(*w*)*|µ*Haar+ sup log*|φv|v* + *u²hbh**D²*
2T2 *v*T*v* *v|∞ v*∤*∞ h*=1

X *µ* !

*− νγνh*(*β*)*mD*+*o*(*D²* +*Dh*(*β*))*.* *ν*=0

P*µ* *j* P*µ* *j* Write*gi*(*x*) =*j*=0*η Ai,j*(*x*). We evaluate*ED* on*yi*:=*j*=0*β Ai,j*(*x*)*,*and thus for*h*(*β*)*≫*1we obtain an injective homomorphism*ψD*: *ED,→x* *−D* *K*J*x*K*.*We filter*x* *−D* *K*J*x*Kas*x* *−D* *K*J*x*K*⊇x¹* *−D* *K*J*x*K*⊇...⊇* *x* *n−D* *K*J*x*K*⊇...*, and we metricize the graded quotients*x* *n−D* *K*J*x*K*/x* *n*+1*−D* *K*J*x*Kby*∥x* *n−D* *∥* *v*= 1for all

(*n*) *−*1 *n−D*
*v∈MK*. We define*ED* :=*ψDx K*J*x*K. For each*n∈*N, the evaluation map*ψD*induces an injective

(*n*) (*n*) (*n*+1) *n−D n*+1*−D* (*n*) (*n*+1)
homomorphism*ψD*: *ED /ED,→x K*J*x*K*/x K*J*x*K*.*Therefore,rank *ED /ED ∈{*0*,*1*}*. Let n o

(*n*) (*n*+1)
*VD* := *n∈*N: rank *ED /ED* = 1. We have#*VD* = rank*ED* =*m*(*D*+ 1). By the Chudnovsky–Osgood

functional bad approximability theorem [34, Theorem 3.2.13], we have*VD ⊂{*0*,*1*,...,*(*m*+*δ*)*D}*once*δ >*0and *D≫δ*1. P P d(*n*) Bost’s slopes inequality in our setting gives deg *ED ≤n∈VD v∈MKhv*(*ψD*). We provide an upper bound

(*n*)
on each local evaluation height*hv*(*ψD*)as follows. For the ease of notation, we will adopt the convention that <u>0</u> 2 = 0and set*ρ* := 1,*κ* := 0, and*η* :=*β*for*v /∈S*. Write*h* (*x*) :=*f* (*x*)*−g* (*x*) = P *µ* (*β* *j* *−η* *j* )*A* (*x*). log 1*−*1 *v v v i i i j*=0 *i,j* Let*L*denote the line bundle*O*([0])onP¹*OK*.

Lemma2.9.*Forv|∞, we have (here we can replaceεby*0*ifv /∈S) the local evaluation height upper bound:*

ZZ

(*n*) *′v* +
*hv*(*ψD*)*≤−n*log*|φ* (0)*|v*+*D* log*|φv*(*z*)*−φv*(*w*)*|µ*Haar+ (*−*(*κv−ε*)*h*(*β*) +*n*log(1*/ρv*)) +*o*(*n*)*.* T²*v*

*Proof.*For simplicity of notation, we drop*v*from the subscript and set*|β|*+:= max(*|β*<u>|,</u>1). An easy reduction, see [34, Lemma 7.4.1], lets us to assume that all*φ* *∗* *g* *i∈O*(D), as well as all*φ* *∗* *Ai,j∈O*(D*ρ*), are holomorphic on their respective closed discs, rather than merely meromorphic on the open discs. P *m m n−D* Given*{Pi}i*=1*⊂K*[1*/x*]*≤D*with*∥yiPi∥≤*1, set*s*:=*i*=1*Pifi*=*cnx* P +*...*, which is a section of the P *⊗D* 1 *m m* line bundle*L* on the formal neighborhood of0inP*K*; we write*s₁* :=*i*=1*Pigi*and*s₂* :=*i*=1*Pihi*. Let (*hi*(*φ*(*z*))*≤n*denote the*O*(*z* *n*+1 )truncation of the*z*-power series*hi*(*φ*(*z*)). Note that P *x* *D* *·s*is a formal function 1 *∗ D ′ n n ∗ D m ∗ D*
onP*K*and*φ* (<u>x</u> *·s*) =*cnφ* (0) *z* +*...*. The function*F*(*z*) :=*φ* (*x ·s₁*) +*i*=1*φ* (*x Pi*)*·*(*hi*(*φ*(*z*))*≤n*is
holomorphic on Dand has the same lowest order term as*φ* *∗* (*x* *D* *·s*). Thereforelog*|z* *−n* *F*(*z*)*|*is subharmonic, and Z log*|cn|*+*n*log*|φ* *′*

(0)*|≤* log*|F*(*z*)*|µ*Haar
Z T

*≤ {|φ* *∗ D ∗*

|log sup|(x P )·φ g|P )·(h|(φ(z))||}µ +O(1)||||
|---|---|---|---|---|---|---|---|
|T 1≤i≤m T 1≤i≤m|D i ∗ D i + T +|D i −D φ L v|i ≤n Haar v|Haar + T 1≤i≤m Haar T|∗ 1≤i≤m|i φ L ∗ i|ν(i) + φ L|

*i* *|,|φ* *∗* (*x* *D*

Z *∗ ν*(*i*) *≤* log sup *{|φ* (*x P*)*|·|β|*+*}µ*Haar+ (*−κh*(*β*) +*n*log(1*/ρ*)) +*O*(1) Z Z *∗* = (*−κh*(*β*) +*n*log(1*/ρ*)) *−* log*∥φ x ∥∗ ⊗D µ* + log sup *∥φ P ∥∗ ⊗D ·|β| µ*Haar+*O*(1) ZZ Z *ν*(*i*) = (*−κh*(*β*) +*n*log(1*/ρ*)) +*D* log*|φ* (*z*)*−φ* (*w*)*|µ* + log sup *∥φ P ∥∗ ⊗D ·|β|*+*µ*Haar+*O*(1)*.* T²

For the third inequality, note that onT,

*∗ −ν*(*i*) *−ν*(*i*) *−κ*+*ε −n* *|φ gi|·|β|*+=*O*(1)*,|*(*hi*(*φ*(*z*))*≤n|·|β|*+=*O |β−η|*max *|bi,j,l|* =*O*(*H*(*β*) *ρ*)*,* 0*≤l≤n,*1*≤i≤m,*0*≤j≤µ*

where*bi,j,l*is the*z* *l* -coefficient of*φ* *∗* *Ai,j*. At the fourth and the fifth lines, by a mild abuse of notation upon embedding by the given*v*: *K ,→*C, we use *L*to denote the line bundle*L*Cequipped with the Bost–Charles Hermitian metric as in [34, § 7.3.1] (i.e., we ignore all other places, only focus on*v*: *K ,→*C). The final equality is a computation due to Bost and Charles performed in [34, (7.3.5), (7.4.3)].

Z *∗ ν*(*i*) It remains to bound log*∗ ⊗D ·|β|*+ *≤i≤m*

||sup ∥φ|P ∥|µ under the conditionlog sup₁||∥y P ∥≤0:|
|---|---|---|---|---|---|
|T 1≤i≤m m|1≤i≤m ∗ i φ L ∗ i φ L|i φ L ν(i) + Haar ν(i) + Haar|Haar T 1≤i≤m m|∗ i φ L i φ L|i i|
|T i=1|||i=1 T|||
|1≤i≤m|i i|||||

Z Z *ν*(*i*) log sup *∥φ P ∥∗ ⊗D ·|β| µ ≤*log sup *∥φ P ∥∗ ⊗D ·|β|*+*µ*Haar T Z X X Z *∗ ν*(*i*) *≤*log *∥φ P ∥∗ ⊗D ·|β| µ* = log *∥φ P ∥∗ ⊗D ·|β|*+*µ*Haar

#### ≤log sup ∥y P ∥+ logm+o(n)≤o(n).

The estimate for*v*∤*∞*is similar, with the subharmonicity oflog*|z* *−n* *F*(*z*)*|*being replaced by the maximum principle for*z* *−n* *F*(*z*). Summing the local estimates we derive for the*n*-th global evaluation height:

X

(*n*) X*r*X X
*hv*(*ψD*) = *bh*max*{n,uhD}−n* log*|φ* *′v*

(0)*|v*+*D* sup log*|φv|v*
*v∈MK*fin*h*=1 *v∈MK*fin*v∈MK*fin T*v* X + + (*n*log(1*/ρu*)*−*(*κu−ε*)*h*(*β*)) +*o*(*n*)*.* *u∈S*

d(*n*)d P P(*n*) We plug our estimates of deg *ED* and*hv*(*ψD*)into the slopes inequality deg *ED ≤n∈VD v∈MKhv*(*ψD*). The optimal choice of*D*for a given*h*(*β*)is found by minimizing

|µ||m||
|---|---|---|---|
|ν=0|ν|u∈S 0||
|(log κ|− ε) q|||
|u|ρ u|u||
|µ||u|−|
|ν=0|ν u 2||u 1 u µ|
|u∈S|−1 u|u∈S u|ν=0 ν|

X X Z !

(2.8) *νγ mh*(*β*)*/D*+ max*{*0*,t*log*ρ* *−* *u* 1 *−*(*κu−ε*)*h*(*β*)*/D}dt.*

Set*q*:=*h*(*β*)*/D*,*χ* := <u>u</u> *−*1for*ρu<*1, and*χ* := 0otherwise. Later we will pick*q*so that*χu≤m*for all *u* *u∈S*. Under this condition*χ ≤m*, a direct computation transforms (2.8) into

X X <u>m² −χ²</u> !

*νγ mq*+ log*ρ −*(*κ −ε*)(*m−χu*)*q* *u∈S* 2 !!! X (*κ −ε*) *q²* X X X *m²* = *−* (*κ −ε*)*− νγ mq*+ log*ρ* *−* *u* 1 *,* log*ρ* 2 2 *u∈S* P P*µ* <u>u∈S(κu−ε)−ν=0νγν</u> This is a quadratic form in*q*, with minimum taken at*q*:= P <u>(κ −ε)</u>2

*m.*Note that the condition
<u>v</u> *u∈S* log*ρ− u* 1 *χu< m*does indeed follow from (2.6) for*ε*sufficiently small. Now we let*h*(*β*)*→∞*and take*D*:=*⌊qh*(*β*)*⌋*. The leading (order*D²*) terms in the slopes inequality give   2 P P*µ* 2 <u>m</u>  X*′* X *−*1 <u>u∈S</u> <u>(κu−ε)−ν=0νγν</u>  log*|φv*(0)*|v−τ*(b)*−* log*ρu*+ P <u>(κ −ε)</u> 2<u>u</u> *−*12 *v∈MK u∈S u∈S* log*ρu*   X ZZ X <u>m</u>   *≤* log*|φv*(*z*)*−φv*(*w*)*|µ*Haar+ sup log*|φv|v,* 2T2 *vz∈*T*v* *v|∞ v*∤*∞*

which with*ε→*0converges to the thesis of the theorem.

3 A dihedral method.We begin by recalling the classical hypergeometric method [54, ch. 1, § 3], by which Thue originally proved his ineffective finiteness theorem on the integer solutions(*X,Y*)*∈*Z² of the equation *aX* *r* *−bY* *r* =*c*for*r≥*3and*a,b,c∈*Z∖*{*0*}*. The hypergeometric equation with three parameters*α,β,γ*is the second-order linear ODE <u>d²F dF</u> *x*(*x−*1) 2 + ((*α*+*β*+ 1)*x−γ*) +*αβF*= 0*,* *dx dx*

with one solution, regular at the singular point*x*= 0, being given by the power series

X *∞ k* *α β* <u>α(α+ 1)···(α+k−1)·β(β+ 1)···(β+k−1) x</u> *F*(*x*) =2*F₁*;*x* :=*.* *γ γ*(*γ*+ 1)*···*(*γ*+*k−*1) *k*! *k*=0

A well-known fact going back to Gauss and Jacobi [48, page 160] is that the Hermite–Padé approximants to h i the hypergeometric functions of the special form2*F₁* *αγ*1 ;*x* are all explicitly given in terms of hypergeometric

polynomials themselves. This applies in particular to the logarithm functionlog(1*−x*) =*−x·*2*F₁* 121 ;*x* as well as the binomial functions(1*−x*) *ν* =2*F₁* *−ν* 11 ;*x*, and we have:

*−ν−n−mνν−m−n* 2 *F₁*;*x −*(1*−x*) *·*2*F₁*;*x* *−m−n −m−n* (3.1)*n*+*ν n*+*ν* *m* <u>m+n+1</u>*−ν*+*m*+ 1*n*+ 1*m*+*n*+1 *m* <u>m+n+1</u> *m*+*n*+1 *m*+*n*+2 = (*−*1) *m*+*n* 2 *F₁*;*x x* = (*−*1) *m*+*n* *x* +*O*(*x*)*.* *m* *m*+*n*+ 2 *m*

In a famous paper [4] in 1964 preceding his first general lower bounds on linear forms in logarithms of algebraic numbers, Baker followed the method of Thue and Siegel [57] to establish the explicit Diophantine inequality *√ √* *|* 3 2*−p/q|>*10 *−*6 *q* *−*2*.*955 by considering the sequence of rational approximations to 3 2obtained from the specializations*m*=*n*,*ν*= 1*/*3, and p <u>x:= 3</u>*/*128in (3.1). A crucial point of the numerology is that the linear *√* forms thus specialized in1and 3 1*−*3*/*128 = (5*/*8) 3 2have exponentially small denominators, for instance of the form 2 *nn* 2 7*n* 3 *⌊n/*2*⌋*. More in line with the Apéry limits method and our holonomy bounds, the generating function of those linear forms is a*G*-function in the sense of Siegel [69, § VII, page 43], obeying a certain third- n o 1 p*−*2 order linear homogeneous ODE on the domainP ∖ 0*,∞,* (1*±* 1*−*3*/*128 )*/*2, overconvergent at the first p *−*2 singularity p <u>((1 +</u> 1*−*3*/*128 )*/*2) *≈*1*.*012, and, as a result, holomorphic all the way up to the next singularity ((1*−* 1*−*3*/*128 )*/*2) *−*2 *≈*28784*.*766. Chudnovsky’s improvements in [38] came from a close study of which primes dividing 2 *nn* actually appear in the denominator, and therefore to compute the exact asymptotics of the true denominator. In more recent times, Bennett has refined the hypergeometric method, improving [11] Baker’s *√* example to the clean bound*|* 3 2*−p/q|> q* *−*2*.*5 */*4, and establishing in collaboration with de Weger the striking theorem [12, 13] that for every*r≥*3and*a,b∈*Zthe original Thue equation*aX* *r* *−bY* *r* = 1has not more than one solution in positive integers(*X,Y*)*∈*N² (in particular, by bridging the gap to the wholly complementary range of applicability of the theory of linear forms in logarithms).

3.1 Multivalence.The behavior of the generating functions of the*m*=*n*diagonal specializations of
the Hermite–Padé forms (3.1)—namely, that they are holonomic and overconvergent at the smallest non-zero singularity—exemplifies the mechanism of overconvergence for Apéry limits described in subsection 2.1. Follow- ing [34], we seek to continue the traditional hypergeometric method by considering the analytic continuations of these functions beyond their convergence discs. Ideally, we can find conformally large, possibly multivalent analytic mappings*φ*: (D*,*0)*→*(C*,*0), and then apply our holonomy bounds. To obtain better multivalence properties, it turns out to be advantageous to ignore the arithmetic denominator savings in [38], and instead take the generating function of (3.1) after first clearing through the binomial coefficient. For*ν∈* *√* <u>Q</u>—as it turns out—we obtain an algebraic (dihedral) generating function on the domain*y∈*P¹ ∖ ((1*±* 1*−x*)*/x*) 2 *,∞* (*y*= 0is no longer a singularity!). We have the clean hypergeometric polynomial generating function identity

X *∞* *−ν−n−m m*+*n* <u>(1−xy)</u> *ν* *F*;*x y* *m* *z* *n* =*.* 2 1 *m,n*=0 *−m−n m* 1*−y−z*+*xyz*

On the*m*=*n*diagonal, this gives, by a standard Cauchy integral (over a “vanishing cycle” [44, 41]):

#### Proposition3.1.Forν∈Qrational of denominatorr, the functions

X *∞*X*n* <u>(n−ν)(n−1−ν)···(k+ 1−ν)</u> *n*+*k* *Aν*(*x,y*) := (*−x*) *n−k* *y* *n*

*n*=0 *k*=0 (*n−k*)! *k*

X *∞* *−ν−n−n* 2*n* (3.2) =2*F₁*;*x y* *n* *∈*ZJ*y,xy/r²*K*,* *n*=0 *−*2*n n*

X *∞* *ν−n−n* 2*n* *Bν*(*x,y*) :=*A−ν*(*x,y*) =2*F₁*;*x y* *n* *∈*ZJ*y,xy/r²*K *n*=0 *−*2*n n*

*are algebraic functions ofyover*Q(*x*)*, with Galois group the spherical triangle group of signature*(2*,*2*,r*)*, that* *isDr, ifris odd, andDr/*2*, ifris even. They form a*C<u>-basis of</u>*y*= 0*formal solutions to the second-order linear* 1 *√* 2 *ODE of “associated Legendre kind” ony∈*P ∖ ((1*±* 1*−x*)*/x*)*,∞ :*

2 2<u>d²f</u>2<u>df</u>2 2 (3.3) (1*−*4*y*+ 2*xy*+*x y*) 2 + 3(*x y*+*x−*2) +*x* (1*−ν*)*f*= 0*.* *dy dy*

*Another*C*-basis of solutions to*(3.3)*are the basic dihedral functions*

<u>x²y+x−2 x²y+x−2</u> cos *ν*arccos <u>2</u> *√* <u>1−x</u> sin *ν*arccos <u>2</u> *√* <u>1−x</u> (3.4) p *and* p*.* 1*−*4*y*+ 2*xy*+*x²y²* 1*−*4*y*+ 2*xy*+*x²y²*

*For|x|≤*1*, the particular linear combinationBν*(*x,y*)*−*(1*−x*) *ν* *Aν*(*x,y*)*spans the one-dimensional* *√* C*-vector space* *of solutions of*(3.3)*that are regular*(“overconverge”)*at the singularityy*= ((1*−* 1*−x*)*/x*) 2 *. The functions* *Aν*(*x,y*)*,Bν*(*x,y*)*of*(3.2)*have the property that, at every finite placev∈M* Q fin( *x,* Q *p* 1*/*(*p−*1))*whenx∈* Q*is* *−*1 Q 1*/*(*p−*1) *p|r−*1 *algebraic, they map the closedv-adic disc|y|v≤*max(1*,|x|v*) *|rp|rp |vto the closed unit disc|Y|v≤*1*.* *√* 2 The local monodromies of (3.3) areZ*/*2Zat the finite singularities*y*= ((1*±* 1*−x*)*/x*), andZ*/r*Z at*y*=*∞*. We take up David and Gregory Chudnovskys’ arithmetic algebraization method [37] for cases of Grothendieck’s*p*-curvature conjecture (as extended by André [2, §§ 1.2–1.4] and Bost [25] when the monodromy group is*a priori*virtually solvable). The exponential map to a commutative algebraic group gives rise [55] to certain entire meromorphic resolutions*φ*(generally in several variables) of growth order*≤*2. One then exploits these resolutions to prove algebraicity (under the running hypotheses) in a manner similar to that of section 2. In our situation, we have an*a priori*algebraic function*H*=*B−ηA*with holonomic rank *√* 2, but one of a high algebraicity degree*∈{r,*2*r}*, with an algebraic Apéry limit of the form*η*= *r* *a*(if we specialize*x*:= 1*−a*with *a∈* Q); and we can take the entire map*φ∈O*(C)to be holomorphic in just one single variable, and with growth order1(for*A*and*B*simultaneously), or1*/*2(for the overconvergent combination*H*:=*B−ηA*). This pair of maps is universal for the general (“spherical triangle type(2*,*2*,∞*)”) ODE onP¹ ∖*{α,β,∞}*having order2 local monodromies around the two finite singularities*α*and*β*. The latter map—crucially for our application, of growth order strictly*<*1—has never apparently been considered in this circle of problems before. In these arrangements, even though both our functions as well as our Apéry limits are*a priori*algebraic, we continue to get striking conclusions when we apply the Diophantine extensions in section 2 of the holonomy bounds to the case of the system*{*1*,H,H²,...,H* *k* *}*, for an optimal choice of the power*k < r*. We can write down explicit entire holomorphic maps*φ*that apply to every local system of ramification type(2*,*2*,•*)onP¹ ∖*{α,β,∞}*, as follows:

Lemma3.2.*Letα̸*=*β, and letf∈*CJ*x*K*be a holomorphic function germ which analytically continues as a* *meromorphic function along all paths in*P¹ ∖*{α,β,∞}, with monodromy of order*2*around bothαandβ.*

*∗* *α*+*β z* p *z*

*1.ψα,βfis meromorphic on*C*, whereψα,β*(*z*) = *·* 1*−*cosh *√* + *αβ·*sinh *√* =*z*+*....*
2 *αβ αβ*

*2.Suppose moreover thatfextends analytically at*
*√ √* *z*=*αalong some pathγfrom*0*toα. Then, for some* <u>β+ α</u> *∗* *choice ofuwithu*:= log <s>√ √</s> *and*tanh (*u*) =*α/β, the pullbackφα,βfis meromorphic on*C*, where* *β− α*

 p 2 

 sinh *u*(*u−z*tanh(*u*)*/α*  (3.5)*φα,β*(*z*) =*α*1*−* 2 = *z*+*...* sinh (*u*)

*The entire holomorphic mapsψα,βandφα,βhave growth orders*1*and*1*/*2*, respectively.*

*−*1 p If*|α|<|β|*, and the path*γ*lies within the disc of radius*|α|*, then one can take*u*= tanh ( *α/β*) to be given by the corresponding convergent power series. Lemma 3.2 can be verified by an elementary but unenlightening calculation, so instead we give some hints as to where these formulas come from. For the first claim, we can pull back via a quadratic map ramifying over*α*and*β*, and thus reduce to the caseP¹ ∖*{*1*,∞}* with monodromyZand universal covering map *ψ*e(*z*) = 1*−e* *−z*. For the second claim, there is a unique quadratic map*h*:P¹ *→*P¹ with*h*(*z*) =*z*+*O*(*z²*)that ramifies over*{β,∞}*, so*h* *−*1

(*∞*) =*{∞}*and the order2singularity
at*β*is resolved; explicitly,*h*(*z*) =*z−z²/*(4*β*). Let*h* *−*1

(*α*) =*{*e*α, β*e*}*. The overconvergence along*γ*pulls back to
an overconvergence along a pathefrom *γ* 0toe*α*(which distinguishese*α*from *β*e). Moreover, the monodromy of*h* *∗* *f* is once again of type(2*,*2*,•*). One can now successively iterate these quadratic maps, and the limit converges—in some neighborhood of*z*= 0—to*φα,β*(where the choice of*γ*determines*u*).

*√* *r*

<u>3.2</u> An effective irrationality type for high order roots.Whereas the
p *r* <u>x=</u>*−*1*/n*specialization to 1*−x*in (3.1) directly constructs a sequence of rational approximations to 1 + 1*/n*which converge fast enough to supply an effective irrationality measure*µ→* *√* 2in the limit*n≫r*1, historically it was not easy to obtain any nontrivial effective irrationality measure for *r* 2for large*r*. This had to wait until 1971 with the first *√* of Baker’s*Sharpening*series of papers [5]. The asymptotic bound*µ*eff( *r*

2)*≪*log*r*in [6] is, up to the absolute
constant, still the state-of-art today. But Theorem 2.6 with the dihedral algebraic construction work together to *√* p directly supply a sub-Liouville effective bound*µ*eff( *r*

2)*≪ r*(log*r*)3. This irrationality measure is essentially of
p Siegel’s strength, but it is effective, and applies just as well to any binomial algebraic number *r* *a/b*. In a way, our *√* argument effectivizes Mahler’s explicit Hermite–Padé treatment [53] of Siegel’s [56] ineffective exponent p 2 *r*for the particular case of binomial numbers *r* *a/b*with0*< a < b*. Thue, Siegel, and Mahler worked with the explicit type I Hermite–Padé form directly for the extended binomial system*{*1*,*(1*−x*) 1*/r* *,...,*(1*−x*) *k/r* *}*and, with an optimal choice of*k < r* p, specialized *x*:= 1*−aq₀* *r* */bp* *r* 0*≈*0for a hypothetical exceptionally good “anchoring” approximation*p₀/q₀ ≈* *r* *a/b*. By Baker’s theorem, such a “Thue ghost lever”*p₀/q₀* is known to*not*exist, and this is the ultimate source of the ineffectivity in the whole Thue paradigm. In contrast, we work with the “dual” system *{*1*,H,...,H* *k* *}*where*H*is the dihedral algebraic generating function of the Hermite–Padé forms of*{*1*,*(1*−x*) 1*/r* *}*, specialized directly at the requisite point*x*= 1*−a/b∈*(0*,*1)*∩*Q. The growth properties of the entire multivalent maps of Lemma 3.2 (2) are restricted to a suitable choice of radius, and input into Proposition 2.4. The ensuing holonomy bound enables us to make a choice of*k*=*m−*1closely similar to Siegel’s (and, by extension, Mahler’s) optimizing choice, but now the Diophantine bound is effective as we have used the multivalence of*φα,β*, in place of the ghost Thue lever*p* *√*<u>0</u> */q₀*, for increasing the overconvergence as far as possible. Concretely in our *r* 2example, consider*H*(*y*) :=*B₁/r*(*−*1*,y*)*−*2 1*/r* *A₁/r*<u>(</u>*−*1*,y*)*∈*QJ*y*K+ 2 1*/r* QJ*y*Kfrom *√* Proposition 3.1, where the corresponding ODE has singularities at *√* *α*= 3*−*2 2(the overconvergent singularity) and*β*= 3 + 2 2. With*K*=Q, we haveb=0, and the*p*-adic convergence radii have*Rp*= 1, for*p*∤*r*, and Q *−*1 Q 1*/*(*p−*1) P P <u>logp</u> *p|rRp*=*rp|rp*. Hence*p∈M*Qfin log*Rp*=*−*log*r−p|r p−*1*≥ −*log*r−*log log*r−O*(1). At the Archimedean place, we select the map*φ∞*(*z*) =*φ*(*z*) :=*φα,β*(*Rz*)where*φα,β*is given by (3.5). Conditionally on *k < r*and the positive denominator, and making use both of the explicit formula (3.5) and its low asymptotic growth order of1*/*2, our holonomy bound reads *√* <u>R</u> (3.6)*k*+ 1*≪ √* *r* *.* log*R−*log (*r*log*r*)*−c₀ −*(*c₀k/µ*eff( 2)) log*R*

*√ √r*p 3 The choices*R*:=*c₁r*log*r*and*k*:=*c₂ r*log*r*give an effective measure of irrationality*µ*eff( 2) *√≪* *r*(log*r*). This computation extends directly to the*K*-relative irrationality measures of arbitrary roots *r* *a*from elements *a∈K*. But to get to Theorem 1.1 by Bombieri’s elementary geometry of numbers reduction in section 4,

we need a bound that has Waldschmidt’s feature of remaining asymptotically sub-Liouville in the uniformity range*r≫*1 +*h*(*a*), as in Bombieri’s [17, Theorem 1]. The best such bounds [61, 46, 36] have the form *|*log*a−r*log*b|u≫pv−d⁴h*max(1*,*log(*r/h*)), with*d*= [*K*:Q],*h*= 1 +*h*(*a*), and a tower*u|v|pv*of places with*u∈MK*( *√ra*),*pv∈M*Q. However, any effective bound of the shape*≫−r/g*(*r/h*)with*g*(*t*) =<u>g</u>*K,v*(*t*)*→∞* *√* 7 is sufficient. (The papers [17, 21, 22] on the Thue–Siegel principle reach a*g*(*t*)proportional to log*t*,*t/*(log*t*), and*t/*(log*t*) 5, respectively.) Our method with applying the arithmetic holonomy bounds to Proposition 3.1 leads <u>1</u>*−*3 quite straightforwardly to a bound with*g*(*t*) =*t²d*(log*t*), at least under the assumption — entirely harmless for the application to Theorem 1.1 — that*r*factorizes suitably. The above example and computation, contained in the next proposition as the special case*K*=Q,*l*= 1, and*a*= 2, extends with Waldschmidt’s uniformity as follows. In the following, we consider*a∈K*in our arbitrary number field*K*. We write*d*:= [*K*:Q], and we consider two alternatives on the place*v∈MK*. *√* *r* Proposition3.3(Archimedean case).*Letl,s∈*N*andr*=*ls. For every placeu|vofK*( *a*)*,*

*√* *r* 1*/r h*(*a*)*/l* *d* 2*d*+1 (3.7)log*| a−b|u≫d−* 1 +*h*(*a*) +*h*(*b*) *e lsd*+1(log*s*)*d*+1*,*

*holds for allb∈K, provideds≥c₃. In particular,*

*√* *r h*(*a*)*/l* [*K*:Q] 2[*K*:Q]+1 (3.8)*µ*eff*,K,u*( *a*)*≪de ls*[*K*:Q]+1(log*s*)[*K*:Q]+1*.*

*Proof.*We describe the basic idea, whose proper detail is deferred to a subsequent publication. By a standard reduction, we may replace*a*by*a* *±m* for some1*≤m≤*6so that*|*1*−a¹* */l* *|* *u≤*1. Apply Proposition 3.1 to the exponent*ν*:= *√* 1*/s*and the specialization*x*:= *√* 1*−a¹* */l* of height*h*(*a*)*/l*+*O*(1). With*H*:= *B₁/s*(1*−a¹* */l* *,y*)*−* *r* *aA₁/s*(1*−a¹* */l* *,y*)*∈K*[*a¹* */l*]J*y*K+ *r* *aK*[*a¹* */l*]J*y*K, we apply Theorem 2.6 to the system *{*1*,H,...,H* *k* *}*, changing the variable notation*x*of section 2 to our present variable*y*, and working over the number field*K* *′* :=*K*(*a¹* */l* )to replace the field denoted *√* *K*there. The extension*K* *′* */K*has degree at most*l*. At each place *√* *w∈MK′* extending *√* *v*, we select*ηw*:=*ζ* *r* *a*for the*l*-th root of unity*ζ*=*ζw*for which the*w*-place of *ζ* *r* *a*is equal to the*u*-place of *r*

*a*. Here again,*k < s*is a parameter to optimize. With*α,β∈*Cthe dihedral ODE
singularities, we take the map*φw*(*z*) :=*φα,β*(*R²z*)of Lemma 3.2, for*w|v*, and the map*φw*(*z*) :=*ψα,β*(*Rz*), for the other Archimedean places*w*∤*v*. This time the holonomy quotient (3.6) reads (upon a positive denominator):

<u>R</u> (3.9)*k*+ 1*≪* <u>d+1</u> *√* *r* *.* *d* log*R−*log (*s*log*s*)*−c₀ −h*(*a*)*/l−c₄ −*(*c₄ kl/µ*eff*,K,u*( *a*)) log*R*

*√* *r* The similar choices of*R*and*k*as in the 2illustrative example now lead directly to the bound (3.8). The uniform dependence on the height*h*(*a*)is traced back to the dependence of the constant*C*in Theorem 2.7.

In the nonarchimedean case we have a closely similar bound, now based on an Archimedean multivalence *p* *n* in Lemma 3.2 together with the special circumstance of Teichmüller representatives:lim*n→∞a ∈µp∞* (*Kv*), if *p*is the residual characteristic of*Kv*.

Proposition3.4(Nonarchimedean case).*Letp*=*p* p *vbe the residual characteristic of √ vandh∈*[1*,r/e*]*a* *parameter. Considerr*=*lswith* *√* <u>l</u>*≡*1 mod*p, wheres≍ r/handl≍ rh. Then, for alla∈Kwithh*(*a*)*≤h,* *and at every placeu|vofK*( *r*

*a*)*,*
*√* *r* <u>2d−1</u> 2 (3.10)*µ*eff*,K,u*( *a*)*≪v,dh*(*r/h*)2*d*log (*r/h*)*.*

#### More precisely, for allb∈K, the conditionr≥c₅himplies

*√* *r* *√* *r* 2*d−*1 2 (3.11)log*| a−b|u≫v,d−* 1 +*h*( *a*) +*h*(*b*) *h*(*r/h*)2*d*log (*r/h*)*.*

*Proof.*We indicate only a brief guideline. A standard reduction allows us to assume that(1*−a*)*/p*is an algebraic*p*-integer. Write*q*:=*p* *n* with*n*a parameter, and apply Proposition 3.1 to the exponent*ν*:= 1*/*(*qs*)and the specialization*x*:= 1*−a* *q/l*, with*|x|w≤|q|w*for all*w|p*, and of height*qh*(*a*)*/l*+*O*(1). As in subsection 5.2 below, the multivalence input will be Archimedean with a choice of radius*R*, this time applied to a map

from Lemma 3.2 (1) at all Archimedean places. Now the holonomy quotient reads (upon a positive denominator):

<u>R+d</u> *−*1 <u>logq</u> (3.12)*k*+ 1*≪v,d* *−*1 *√* *r* *.* log*R*+*d* log*q−*log (*s*log*s*)*−c₆ −qh*(*a*)*/l−*(*c₆ kl/µ*eff*,K,u*( *a*)) log*q* p 1*/d* 1*−*1*/d* 1*−*1*/d* Select*q≍ps≍ r/h*, so that*qh*(*a*)*/l≪*1, and*R≍c*6(*s*log*s*)*/q ≍s* log*s*. With*k*:=*⌊c₇ s* log*s⌋* the holonomy bound (3.12) amounts to (3.10). The refinement to (3.11) is once again routine from tracking the constant*C*in Theorem 2.7, as we will do in proper detail in a subsequent paper.

3.3 A new proof of the transcendence of*π*and other logarithms.If we take the*ν→*0limit
2 2 *−*1*/*2 of (3.3), we obtain an ODE whose solutions are given by*A*(*x,y*) := 1*−*4*y*+ 2*xy*+*x y* and*B*(*x,y*) := p 2*A*(*x,y*) log 1*−x* 1 +*xy−* 1*−*4*y*+ 2*xy*+*x²y² /*2, and such that*H*:=*B*(*x,y*)*−*log(1*−x*)*A*(*x,y*)is the

*y*-generating series of the diagonal Hermite–Padé approximants of the logarithm function [34, § 3.3.7]. The domain *√* *y∈*P¹ ∖*{*((1*±* 1*−x*)*/x*)*,∞}*and overconvergence property of*H*are exactly the same as in the discussion with the algebraic dihedral functions in subsection 3.1, but now*H*is a transcendental function with an infinite dihedral monodromy*D∞∼*= (Z*/*2Z)*∗*(Z*/*2Z), and correspondingly*B∈*Q[*x*]J*y*Khas[1*,...,n*]type denominators. Examining the analog of the holonomy quotients (3.9) and (3.12) leads in this context to a new proof of the *×* transcendence of the complex and*p*-adic logarithmslog*a*at all algebraic arguments*a*= 1*−x∈* Q ∖*{*1*},→*C *×* or*a∈* Q ∖*µp∞,→*C*p*with*|*1*−a|p<*1. We illustrate this on the case of*π*(with*x*= 2). Replacing*y*by*iz*, we apply the dihedral method to*H*(*z*) :=*B*(*z*)*−πA*(*z*)on*z∈*P¹ ∖*{−*1*/*2*,*1*/*2*,∞}*, where:

X <u>z</u>*n*<u>Z</u> (3.13)*A*(*z*) := (1*−*4*z²*) *−*1*/*2 *∈*ZJ*z*K*, B*(*z*) :=*−*2*A*(*z*) arcsin(2*z*)*∈.* [1*,...,n*] *n≥*0

If*π*were contained by some number field*K*of some degree*d*, the system*{*1*,H,...,H* *k* *}*would fit Theorem 2.6 P*k*
with type[1*,...,n*][1*,...,n/*2]*···*[1*,...,n/k*], which has*τ*(b) =*j*=11*/j*= log*k*+*O*(1). At this point, taking
again the maps*φ−*1*/*2*,*1*/*2(*R²z*)at one (the “overconvergent”) embedding*K ,→*Cand*ψ−*1*/*2*,*1*/*2(*Rz*)at the*d−*1 other complex embeddings, the—qualitative, for simplicity—holonomy quotient bound similar to (3.9) becomes <u>d+1</u> P*k*<u>d</u> *k*+ 1*≪R* *d* log*R−j*=11*/j,*provided a positive denominator. With the choice of radius*R*:= (4*k*)*d*+1, this yields a contradiction for*k≫d*1. The alternate specialization*x*=*−*1recovers exactly the approximations used by [1, 59] to produce an explicit irrationality measure forlog 2. In contrast, the*x*= 2specialization considered above does not even directly give a sequence of rational numbers converging to*π*, but yet still leads to the transcendence of*π*, and even to explicit (if not impressive) irrationality measures such as*µ*(*π*)*≤*15*.*086.

4 Conclusion of the new proof of Theorem 1.1.In Propositions 3.3 and 3.4 we constructed a monotonic function*g*=*gK,v*:R*≥*0*→*R*>*1which can be made fully explicit, depending only on*K* p <u>andvand</u> havinglim*x→∞g*(*x*) =*∞*, such that, for all*r∈*Npossessing a factor*l≍*1+*h*(*a*), resp. a factor*l≍ r*(1 +*h√*(*a*)) congruent to1 mod*p*, the following lower bound in two logarithms holds uniformly for all places*u|v*of*K*( *r*

*a*)
and all elements*a,η∈K*:

(4.1)log*|*1*−a¹* */r* *η|u≥−* log 2 +*h*(*a¹* */r* ) +*h*(*η*) *r g*(*r/h*(*a*))*.*

Construct*c₈*(*K,v,ε*)*∈*R*≥*1so that*gK,v*(*x*)*≥*2*/ε*for all*x≥c₈*(*K,v,ε*). Then, for all exponents*r*that meet our *ad hoc*factorizability condition for (4.1), we derive:

(4.2)*a,η∈K*with*r≥c₈*(*K,v,ε*)*h*(*a*) =*⇒ |*1*−a¹* */r* *η|u≥H*(*a*) *−ε/*2 (2*H*(*η*)) *−εr/*2 *.*

The next type of argument to conclude Theorem 1.1 is due to Bombieri [17, § 8] and is now standard. The simplest form of [17, Lemma 4] is:

Lemma4.1.*Considern₁,...,nt∈*Z*and two integer parametersQ,N∈*N*. There exists a positive integerr*
*of the formr*=*Q*!*N/qfor someq∈{*1*,...,Q}and rational integersp₁,...,pt∈*Z*satisfying*

(4.3)*|ni−rpi|≤rQ* *−*1*/t* *, i*= 1*,...,t.*

*Proof.*Dirichlet’s approximation theorem applied to the vector(*n₁/Q*!*N,...,nt/Q*!*N*)and with*Q*as the Dirichlet parameter gives a simultaneous rational approximation(*p₁/q,...,pt/q*)with some common denominator *q∈{*1*,...,Q}*for which (4.3) holds with*r*:=*Q*!*N/q∈*N.

*Remark*4.2.Of course, one can replace*Q*!in this argument by the lowest common multiple[1*,...,Q*]. Bombieri and Cohen used a slightly more involved version [17, Lemma 4], [21, § 6] with weights, which for large *h*(*A*)leads to the bounds with (1.4). We suppress this feature for our introductory purposes in this paper.

Consider an arbitrary*γ*=*ζξ₁* *n* 1 *···ξtn* *t* as in Theorem 1.1, where*ζ∈*Γtorsis a root of unity and*ξ₁,...,ξt*are generators for the free partΓ*/*Γtors. To bound the height of*γ*means to bound the largest absolute value of an exponent*ni*. With the*r*and the*p₁,...,pt*coming from Lemma 4.1, there exists a decomposition

*γ*=*a₀η* *r* *, η*:=*ξ₁* *p* 1 *···ξtp* *t* *, a₀* :=*ζξ₁* *n* 1 *−rp*1 *···ξtn* *t* *−rpt* *,*with*h*(*a₀*)*≤c₉*(Γ)*rQ* *−*1*/t* *.*

We arrive at a coset representative*a*:=*Aa₀ ∈Aγ*Γ *r* *< A*Γwith height satisfying

(4.4)*|h*(*a*)*−h*(*A*)*|≤h*(*a₀*)*≤c₉*(Γ)*rQ* *−*1*/t* *.*

#### In Lemma 4.1, we select

(4.5)*Q*=*Q*(*K,v,*Γ*,ε*) :=*⌈*(2*c₈*(*K,v,ε*)) *t* *c₉*(Γ) *t* *⌉,*

getting by (4.4) the bound*h*(*a*)*≤h*(*A*) +*r/*(2*c₈*(*K,v,ε*))*.*Upon changing the coset representative*A*of*A*Γ, for the purpose of proving Theorem 1.1 we may and do assume that*h*(*A*)*≥L*, with another and arbitrary *√* constructive function *√* *L*:=*L*(*K,v,*Γ*,ε*)of the data which we are free to select later. Choose*α*:= *r* *a*in a place *u|v*of*L*:=*K*( *r*

*a*)to be the branch closest to the*K*-rational element*η*
*−*1 *∈*Γ*⊂K*. Then(*αη*) *r* =*Aγ*. To supply the requisite exponent factorization*r*=*ls*, we will take the parameter*N*in Lemma 4.1 to be a prime power*N*=*g* *m*, where*g∈{*2*,*3*}*is2unless*v*is nonarchimedean of residual characteristic2, and*g*= 3in the latter case.*DefineNto be the smallest power ofgthat exceeds*2*c₈*(*K,v,ε*)*h*(*A*)*/*(*Q−*1)!*.*Our remark regarding *h*(*A*)*> L*then allows us to assume*N > Q*! 2. This in turn ensures that*r*=*NQ*!*/q*does indeed possess both requisite factorizations. The bound (4.1) is therefore in place, and (4.2) follows. Our (or rather Bombieri’s) choices of*Q*and*N*were selected precisely to supply the condition*r≥* *c₈*(*K,v,ε*)*h*(*a*)for (4.2). First, (4.4) with the choice (4.5) give*h*(*a*)*≤h*(*A*) +*r/*(2*c₈*(*K,v,ε*)). Then the requisite bound*r≥c₈*(*K,v,ε*)*h*(*a*)follows from the implication

(4.6)*r≥*(*Q−*1)!*N≥*2*c₈*(*K,v,ε*)*h*(*A*) =*⇒r≥c₈*(*K,v,ε*) (*h*(*A*) +*r/*(2*c₈*(*K,v,ε*)))*≥c₈*(*K,v,ε*)*h*(*a*)*,*

In the direction opposite to (4.2), as in [17, Equation (8.4)], we have

(4.7)*|*1*−αη|u<*2 *r* *|*1*−Aγ|v≤*2 *r* *H*(*γ*) *−ε* *≤*2 *Q*!*N* *H*(*A*) *ε* *H*(*Aγ*) *−ε* = 2 *Q*!*N* *H*(*A*) *ε* *H*(*αη*) *−εr* *,*

under our assumption (1.1) in the theorem-under-proof. Together these conditions bound*h*(*αη*)*≤c₁₀*(*K,v,*Γ*,ε*), therefore*h*(*Aγ*)*≤c₁₀*(*K,v,*Γ*,ε*)*r≤c₁₀*(*K,v,*Γ*,ε*)*Q*!*N*. Hence ultimately*h*(*γ*)*≤h*(*A*) +*h*(*Aγ*)*≤h*(*A*) + *c₁₀*(*K,v,*Γ*,ε*)*Q*!*N≤c₁₁*(*K,v,*Γ*,ε*)(1 +*h*(*A*))due to the choice of*N*. We arrive at*C*(*K,v,*Γ*,ε*) :=*c₁₁*(*K,v,*Γ*,ε*).

5 Irrationality measures: Examples.We finish with two illustrative examples of Theorem 2.6 and its variants. The first is an irrationality measure for*L*(2*,χ−*3), making one of the main irrationality results of [34] effective (see Theorem 2.7). The second is the irrationality of*ζ₂*(5)*∈*Q₂, which in early 2020 had been our first joint result in this collaboration.

5.1 An irrationality measure for*L*(2*,χ−*3).We can apply Proposition 2.4 (in the form Theorem 2.5) to
give an explicit irrationality measure for*L*(2*,χ−*3)using the explicit template*φ*(*z*) =*h*(*ψ*(*z*))of [34, Def A.4.2]. The overconvergent singularity in this setting corresponds to*−*1*/*72. The unique preimage*x*of*−*1*/*72of*h*in the image of*ψ*(*z*)is computed in ([34, Lemma A.4.4]); the*ρ*with*ψ*(*ρ*) =*x*and thus*φ*(*ρ*) =*−*1*/*72is

*ρ∼*0*.*000049668*−*0*.*000070341*i,|ρ* *−* *|<*11614*.*

Precisely7of our*m*= 14functions are genuine (Lemma [34, 12.1.1]), and so*γ*= 1*/*2. Thus (2.5) becomes

<u>11.845</u>
(5.1)14*<* 5448339453535586608000000000 27 191 *κ−*(1*/*4) log 256*· −* + *−*log(11614) 2 8658833407565631122430056127 80 49 *κ*

As*κ→∞*, the RHS converges to13*.*9938*... <*14(cf. [34, A.5.1]), which shows that*L*(2*,χ−*3)*/∈*Q. From (5.1), we deduce a contradiction as soon as*κ*is sufficiently large. Explicitly, we deduce: <u>p 1</u> Theorem5.1.*For allp/q∈*Q*except possibly a finite and computable list, we have L*(2*,χ−*3)*− >* 24781 *.* *q q*

The same theorem (and proof) holds with*L*(2*,χ−*3)replaced by anyQ-linear combination of*L*(2*,χ−*3)and*π²*.

5.2 The irrationality of*ζ₂*(5)*∈*Q₂.Let*W*
+ be the space of continuous homomorphisms*κ*:Z *×* *p→*C *×* *p* with*κ*(*−*1) = 1. The*p*-adic zeta function*ζp*(*κ*)is a rigid analytic function on*W* + away from the point*κ*= 1, at which it has a simple pole. If*κ*has the form*x7→χ*(*x*)*x* *k* for an integer*k*, then*ζp*(*κ*) =*Lp*(*χ,*1*−k*), where*Lp*(*χ,k*)is the Kubota–Leopoldt*p*-adic*L*-function [47]. If*κ*has the form*x7→x²* *k* for an integer*k*, then we write*ζp*(1 + 2*k*) :=*ζp*(*κ*). For*complexs*, write*ζ* *∗*

(*s*) = (1*−p*
*−s* )*ζ*(*s*)for the*p*-deprived zeta function, that is, the usual Riemann zeta function with the local factor at*p*removed. For a negative integer*k*, there is an equality

(5.2)*ζp*(1 + 2*k*) =*ζ* *∗* (1 + 2*k*)

which should be interpreted as meaning that both values (*a priori*elements ofC*p*andCrespectively) are both insideQand are equal. For a*positive*integer*k*, the continuity of*ζp*(*κ*)together with (5.2) implies the equality

(5.3)*ζp*(1 + 2*k*) = lim *ζ* *∗* (1 + 2*m*)*,* *m→k*

where the limit is is over*m∈*Zsubject to the condition that2*m≡*2*k*mod*p−*1and the topology onZ is induced from the inclusionZ*⊂*Z*p*. One can view (5.3) as interpolating the Kummer congruences on the Bernoulli numbers. The characterization of*ζp*(1 + 2*k*)relevant for us is that, for any2*k∈*Z∖*{*0*}*, it is the unique *p*-adic number for which the formal power series   X *∞*X *∗*<u>ζp(1 + 2k)</u> *−*2*k−*1*n* (5.4)*E−*2*k*:= + *d q ∈*Q*p*+*q*QJ*q*K 2 *n*=1 *d|n,p*∤*d*

is the*q*-expansion of an overconvergent*p*-adic modular form of levelΓ₀(*p*)and weight*−*2*k*([40, §2.2]). The specializations*E₂* *∗k* when*k*is a*positive*integer are just the classical*p*-stabilized Eisenstein series of levelΓ₀(*p*); they have coefficients inQby (5.2). We now prove that the2-adic zeta value*ζ₂*(5)*∈*Q₂ is irrational.

<u>p 1</u> Theorem5.2.*For sufficiently largeporq, we have ζ₂*(5)*− >* 20 *.* *q* 2 max(*|p|,|q|*)

*Proof.*We begin with the same setup as [33], where it is proved that*ζ₂*(3)*/∈*Q. The new input is to consider a non-trivial template*φ*(*z*)at the Archimedean place. We have an identification*X₀*(2) *∼*= P¹*x*with the Hauptmodul

Y *∞* <u>∆(2τ)</u>*n* 24 (5.5)*x*=*x*(*q*) := =*q* (1 +*q*)*,* ∆(*τ*) *n*=1

where the ordinary locus of*X₀*(2)is given by the two components*|x|*2*≤*1and*|x|*2*≥*2 12 and the complementary annulus is the supersingular locus. We may formally invert (5.5) to obtain the expansion

#### q=x−24x² + 852x³ −35744x⁴ +···∈x+x²ZJxK.

We now consider (for*p*= 2) the following pair of Eisenstein series (5.4):

*∗k ∗*<u>ζ₂(1 + 2k)</u> *E₂ ∈*Q+*x*ZJ*x*K*, E−*2*k∈* +*x*QJ*x*K*.*

We have*τ*(*E₂* *∗k*

(*x*)) = 0in the*x*-coordinate and*τ*(*E−*
*′* 2*k*(*x*)) = 2*k*+ 1in the*x*-coordinate, where*E−* *′* 2*k∈x*QJ*x*K is*E−* *∗* 2*k*with the constant term omitted. Suppose for contradiction that*ζ₂*(2*k*+ 1)*∈*Q, so that*E−* *∗* 2*k∈*QJ*x*K. It follows that the overconvergent modular*functionH*:=*E₂* *∗k* *E−* *∗* 2*k*forΓ₀(2)*has rational coefficients*and satisfies *τ*(*H*) = 2*k*+ 1. One finds that radii*Rp*= 1for*p /∈{*2*,∞}*. For*p*= 2, Buzzard’s theorem [32, Thm 5.2] gives analyticity of*E₂* *∗k* and thus of*H*on the union of the component of the ordinary locus containing*∞*and the entire supersingular locus. This region is precisely the disk*|x|*2*< R₂* of radius*R₂* = 2 12 : hence this is (a lower bound for) the2-adic convergence radius of the power series*H*(*x*). The Archimedean convergence radius of the power series*H*(*x*)is1*/*64. For*k*= 1, the usual Apéry argument gives that*ζ₂*(3)*/∈*Q, and this is essentially the content of [33]. For*k*= 2, it is crucial that we exploit the analytic continuation of*H*(*x*)to a region beyond this disc. In particular,*H*(*x*) =*H*(*x*(*q*))is analytic on the larger region*{|q|<*1*}*, which has conformal radius64times the naïve disc in the coordinate*x*. As in [34, §A], the goal is to choose a simply connected regionΩ*⊂D*(0*,*1) so that*x*(*q*)restricted toΩis not too large and yet the conformal radius ofΩis not too small. Without trying circ<u>2 3</u> too hard to optimizeΩ, we initially chooseΩto be the circle:Ω = Ω = *z∈D*(0*,*1)*, z*+ *≤*, and thus 5 5 (composing*x*(*q*)with the standard uniformization*D*(0*,*1)*→*Ω circ sending0to0) the choice

Y *∞ n* 24 *z z z* *φ*(*z*) =*x* = 1 +*.* 2*z*+ 3 2*z*+ 3 *n*=1 2*z*+ 3

with*|φ* *′*

(0)*|*= 1*/*3. By Kontsevich and Zagier ([49], the proof of Fact 1 in section 2.3), the power series*H*(*x*)
satisfies a linear inhomogeneous differential equation overQ(*x*)of the exact minimal order5 = 2*k*+ 1, so that the functions1*,H*(*x*)*,H* *′*

(*x*)*,H* *′′*
(*x*)*,H* *′′′*
(*x*)and*H* (*iv*)
(*x*)exhibit*six*Q(*x*)-linearly independent elements of the space
*V φ₂*(*z*) = 2 *−*12 *z, φ∞*(*z*) =*φ*(*z*); (5) *⃗*. With*Rp*= 1for*p̸*= 2and*R₂* = 2 12, and with*r*= 1,b= (0*,*5*,*5*,*5*,*5*,*5)

X6 <u>1 35</u> and*τ*(b) = 5(2*i−*1) = *·*5, our holonomy bound Theorem 2.1 implies that 36 *i*=2 36 RR P <u>T</u>2 <u>log|φ(z)−φ(w)|+plogRp</u> 2*.*13322*...*+ 12 log 2 (5.6) 6*≤m≤* *′* P = = 4*.*43206*... <*6*,* log*|φ* (0)*|*+*p*log*Rp−τ*(b) *−*log 3 + 12 log 2*−*175*/*36

which is the desired contradiction. We now turn to the irrationality measure. Of the*m*= 6functions, only one lies inQJ*x*K. Hence*γ*= 1*/*6. With*ρ₂* = 2 *−*12, we get an irrationality measure for any*κ*satisfying (cf. (5.6))

2*.*13322*...*+ 12 log 2
(5.7) 6*>*<u>2(1−γ)κ−(1−γ)</u>2*,* *−*log 3 + 12 log 2*−*175*/*36*−*12 log(2) *κ* 2

or*κ∼*22*.*0724. This can be improved with a more involved choice ofΩ. For example, consider the alternate *≃* lune choice*φ*(*z*) =*x*(*ψ*(*z*))with the lune contour [34, (A.1.1)]*ψ*: *D*(0*,*1) *−→*Ω *⊂ D*(0*,*2*/*3)given explicitly by: s! 2 2 2 (5 2 + 2 2

) 2(54*−*6*·*5222+ 24)
2 14 *ψ*(*z*) = *h −z,* = *·* 2 2 1 +*z−* 1*−* 2 2 2 *z*+*z* = *·z*+*...* 3 5 3 2(5 *−*2 ) (5 + 2 ) 29

This leads to the estimate*κ <*19*.*7439*<*20, where the analogue of (5.7) is

<u>3.92881...+ 12 log 2</u>
6*<* <u>2(1−γ)κ−(1−γ)</u>2 *.* (log 14*−*log 29) + 12 log 2*−*175*/*36*−*12 log(2) *κ* 2

We bound the value of the Bost–Charles integral above by the rearrangement integral [34, Prop 8.1.13] which is easier to compute rigorously.

*Remark*5.3.As far as the qualitative irrationality in Theorem 5.2 is concerned, the proof of*ζ₂*(5)*/∈*Qneither requires the full force of the holonomy bounds in [34], nor even of their precursors in [35]. Indeed, the proof goes through (with the same*φ∞*corresponding toΩ circ ) even after replacing the Bost–Charles integral term in the numerator bysupTlog*|φ|*, and*τ*(b)by*τ*= 5. The corresponding computation for (5.6) is: P Q *∞ n* 24 <u>max log|φ(z)|+plogRp log (1/5)</u> <u>n=1(1 + (1/5)) + 12 log 2</u> (5.8)6*≤m≤* *′* P = = 5*.*52667*... <*6*.* log*|φ* (0)*|*+*p*log*Rp−τ −*log 3 + 12 log 2*−*5

We proved such bounds (together with the application to*ζ₂*(5)) in 2020 (see [34, §15.7]), but we put the argument aside in order to work towards the main theorems of [34]; we apologize for the delay! Quite recently, Lai, Sprang, and Zudilin [50] have found a completely new proof of the irrationality of*ζ₂*(5), more in the spirit of Apéry’s original argument, by working with a differential equation with better convergence properties. The corresponding local system in their case appears to have a genuinely different geometric origin, coming from a moduli space of Calabi–Yau3-folds rather than a symmetric power of the Picard–Fuchs equation of a modular curve. Neither of these results, however, have any direct bearing on the (ir)rationality of the classical*ζ*(5). 2

Acknowledgments.As discussed in [34], our work on arithmetic holonomy bounds owes an obvious debt to the mathematics of the Chudnovskys [37, 38], André [2], Bost [25], and Bost–Charles [26].

References

[1]K. Alladi and M. L. Robinson,*Legendre polynomials and irrationality*, J. Reine Angew. Math., 318 (1980), pp. 137–155.

[2]Y. André,*G-Functions and Geometry*, no. E13 in Aspects of Mathematics, Friedr. Vieweg Sohn, Braunschweig, 1989.

[3]Y. André,*Galois theory, motives and transcendental numbers*, in Renormalization and Galois theories, vol. 15 of IRMA Lect. Math. Theor. Phys., Eur. Math. Soc., Zürich, 2009, pp. 165–177. *√* 3 [4]A. Baker,*Rational approximations to* 2*and other algebraic numbers*, Quart. J. Math. Oxford Ser. (2), 15 (1964), pp. 375–383.

2 One may wonder why one can prove the irrationality of*ζ*2(5)*∈*Q2but not the irrationality of*ζ*(5)*∈*R. We give a heuristic explanation why the first problem is easier. Let*MT*(Z)denote the Tannakian category of mixed Tate motives overZ. Associated to*MT*(Z)is aQ-algebra of real (fixed by complex conjugation) motivic periods*P*[27]. The comparison theorem between Betti cohomology and de Rham cohomology (overC) induces a period map*P →* R, and Grothendieck’s period conjecture implies that this map is injective [3]. A consequence of this conjecture is that theQ-algebra generated by*ζ*(2)and the odd values*ζ*(2*k*+ 1) for*k≥*1is free on these generators; equivalently, that these values are all transcendental and moreover algebraically independent. What is perhaps surprising at first is that the*p*-adic analogue of this story behaves somewhat differently [14, 45]. One of the most basic manifestations of this difference is that the*p*-adic comparison theorem naturally places the*p*-adic analogue of2*πi*as an element in*B*dR + which maps to zero inC*p*. In particular, the only sensible definition of*ζp*(2)returns*ζp*(2) = 0([63, Rem 3.7]). One nonetheless conjectures [64] that theQ-algebraQ(*ζp*(3)*,ζp*(5)*,ζp*(7)*,...*)is free (on the obvious generators). Let us consider how the vanishing of*ζp*(2)affects approaches to irrationality. The first step in any Apéry type scheme is to produce a motivic local system where the corresponding*L*-value arises as a period. One issue, when trying to construct such local systems is that various periods get “mixed” together and it is hard to separate the period one is particularly interested in. (One interesting discussion of these issues from a geometric point of view can be found in [28].) The point is now that,*p*-adically, the vanishing of*ζp*(2)makes it easier to realize the odd zeta values on their own. Relevantly for us, the construction in [33] directly generalizes to produce an ODE overP1∖*{*0*,−*1*/*26*,∞}* associated to*ζ*2(2*k*+ 1)for any*k*; we know of no simple analogous construction for*ζ*(2*k*+ 1)*∈*R. As another example; the ODE for the2-adic Catalan’s constant in [33] has the form*LF*= 0overP1∖*{*0*,−*1*/*24*,∞}*where 2<u>d</u> 2 2<u>d</u> *L*=*x*(1 + 16*x*) 2 + (1 + 16*x*) *−*4*.* *dx dx* Up to scaling this is a hypergeometric equation which one can solve explicitly, namely, with: 1*/*21*/*2 1*/*21*/*21*/*2 1*/*2 (5.9)*A*(*x*) = (1 + 16*x*) *·*2*F*1;*−*16*x, C*(*x*) = (1 + 16*x*) *·*2*F*1; 1 + 16*x.* 1 1 The holomorphic solution*B*(*x*)*∈*QJ*x*Kto the non-homogenous equation*LF*= 1+16*x*with*B*(0) = 0and*B′*(0) = 1is of denominator type*τ*= [1*,*2*,...,n*]2. Another solution to this equation*LF*= 1 + 16*x*is given explicitly by <u>1 + 16x</u> 111 *D*(*x*) =*− ·*3*F*2; 1 + 16*x.* 4 3*/*2 3*/*2 Over the real numbers,*D*(*x*)is singular at*x*= 0, and we have the equality <u>G π</u>2 (5.10)*D*(*x*) =*B*(*x*)*− ·A*(*x*)*− ·C*(*x*)*,* 2 16 4 where*G∈*Ris now the usual Catalan’s constant. In contrast,2-adically, we see that*D*(*x*)converges for*|*1 + 16*x|*2*<*2, or for*|x|*2*<*28, and so it is certainly regular at*x*= 0. Now the2-adic avatar of (5.10) simplifies to the formula <u>G2</u> (5.11)*D*(*x*) =*B*(*x*)*− ·A*(*x*)*,* 2 in which*G*2*∈*Q2is the2-adic Catalan constant. Thus (5.11) realizes*G*2as an Apéry limit. The key point is now that (5.10) is precisely the “same” equation as (5.11) as long as we interpret the2-adic meaning of(2*πi*)2to be zero, but Apéry’s method only allows one to deduce that*G*2*∈*Q2∖Q, but not that*G∈*R∖Q. That said, while this is an argument to explain why the*p*-adic zeta values of small weight should be easier to study than their Archimedean counterparts, there is also the contrasting remark that we can’t as yet even rule out the possibility that*ζp*(3) = 0for all sufficiently large*p*, let alone prove that all those values are irrational.

[5]A. Baker,*A sharpening of the bounds for linear forms in logarithms*, Acta Arith., 21 (1972), pp. 117–129.

[6]A. Baker,*Recent advances in transcendence theory*, Trudy Mat. Inst. Steklov., 132 (1973), pp. 67–69, 264.

[7]A. Baker,*A sharpening of the bounds for linear forms in logarithms. II*, Acta Arith., 24 (1973), pp. 33–36.

[8]A. Baker,*Transcendental number theory*, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 2022. With an introduction by David Masser, Reprint of the 1975 original.

[9]A. Baker and G. Wüstholz,*Logarithmic forms and group varieties*, J. Reine Angew. Math., 442 (1993), pp. 19–62.

[10]A. Baker and G. Wüstholz,*Logarithmic forms and Diophantine geometry*, vol. 9 of New Mathematical Monographs, Cambridge University Press, Cambridge, 2007.

[11]M. A. Bennett,*Effective measures of irrationality for certain algebraic numbers*, J. Austral. Math. Soc. Ser. A, 62 (1997), pp. 329–344.

[12]M. A. Bennett,*Rational approximation to algebraic numbers of small height: the Diophantine equation* *|ax* *n* *−by* *n* *|*= 1, J. Reine Angew. Math., 535 (2001), pp. 1–49.

[13]M. A. Bennett and B. M. M. de Weger,*On the Diophantine equation|ax* *n* *−by* *n* *|*= 1, Math. Comp., 67 (1998), pp. 413–438.

[14]A. Besser, P. Buckingham, R. de Jeu, and X.-F. Roblot,*On thep-adic Beilinson conjecture for* *number fields*, Pure Appl. Math. Q., 5 (2009), pp. 375–434.

[15]F. Beukers,*Irrationality proofs using modular forms*, 1987. Journées arithmétiques (Besançon, 1985).

[16]Y. Bilu and Y. Bugeaud,*Démonstration du théorème de Baker–Feldman via les formes linéaires en deux* *logarithmes*, J. Théor. Nombres Bordeaux, 12 (2000), pp. 13–23.

[17]E. Bombieri,*Effective Diophantine approximation on*G*m*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 20 (1993), pp. 61–89.

[18]E. Bombieri,*The equivariant Thue–Siegel method*, in Arithmetic geometry (Cortona, 1994), vol. XXXVII of Sympos. Math., Cambridge Univ. Press, Cambridge, 1997, pp. 70–86.

[19]E. Bombieri,*Diophantine equations in low dimension*, Atti Accad. Naz. Lincei Cl. Sci. Fis. Mat. Natur. Rend. Lincei (9) Mat. Appl., (2000), pp. 11–29. Mathematics towards the third millennium (Rome, 1999).

[20]E. Bombieri,*Forty years of effective results in Diophantine theory*, in A panorama of number theory or the view from Baker’s garden (Zürich, 1999), Cambridge Univ. Press, Cambridge, 2002, pp. 194–213.

[21]E. Bombieri and P. B. Cohen,*Effective Diophantine approximation on*G*m. II*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 24 (1997), pp. 205–225.

[22]E. Bombieri and P. B. Cohen,*An elementary approach to effective Diophantine approximation on*G*m*, in Number theory and algebraic geometry, vol. 303 of London Math. Soc. Lecture Note Ser., Cambridge Univ. Press, Cambridge, 2003, pp. 41–62.

[23]E. Bombieri and W. Gubler,*Heights in Diophantine Geometry*, no. 4 in Cambridge New Mathematical Monographs, Cambridge University Press, 2006.

[24]E. Bombieri, A. J. Van der Poorten, and J. D. Vaaler,*Effective measures of irrationality for cubic* *extensions of number fields*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 23 (1996), pp. 211–248.

[25]J.-B. Bost,*Algebraic leaves of algebraic foliations over number fields*, Publ. Math. Inst. Hautes Études Sci., (2001), pp. 161–221.

[26]J.-B. Bost and F. Charles,*Quasi-projective and formal-analytic arithmetic surfaces*, 2022. arXiv:2206.14242v2.

[27]F. Brown,*Notes on motivic periods*, Commun. Number Theory Phys., 11 (2017), pp. 557–655.

[28]F. Brown and W. Zudilin,*On cellular rational approximations toζ*(5), 2022. arXiv:2210.03391v2.

[29]Y. Bugeaud,*Bornes effectives pour les solutions des équations enS-unités et des équations de Thue–Mahler*,

J. Number Theory, 71 (1998), pp. 227–244.
[30]Y. Bugeaud,*Linear Forms in Logarithms and Applications*, vol. 28 of IRMA Lectures in Mathematics and Theoretical Physics, European Mathematical Society (EMS), Zürich, 2018.

[31]Y. Bugeaud and M. Laurent,*Minoration effective de la distancep-adique entre puissances de nombres* *algébriques*, J. Number Theory, 61 (1996), pp. 311–342.

[32]K. Buzzard,*Analytic continuation of overconvergent eigenforms*, J. Amer. Math. Soc., 16 (2003), pp. 29–55.

[33]F. Calegari,*Irrationality of certainp-adic periods for smallp*, Int. Math. Res. Not., (2005), pp. 1235–1249.

[34]F. Calegari, V. Dimitrov, and Y. Tang,*The linear independence of*1*,ζ*(2)*, andL*(2*,χ−*3), 2024. arXiv:2408.15403.

[35]F. Calegari, V. Dimitrov, and Y. Tang,*The unbounded denominators conjecture*, J. Amer. Math. Soc., 38 (2025), pp. 627–702.

[36]K. C. Chim,*Lower bounds for linear forms in twop-adic logarithms*, J. Number Theory, 266 (2025), pp. 295–

349.
[37]D. V. Chudnovsky and G. V. Chudnovsky,*Applications of Padé approximations to the Grothendieck* *conjecture on linear differential equations*, in Number theory (New York, 1983–84), vol. 1135 of Lecture Notes in Math., Springer, Berlin, 1985, pp. 52–100.

[38]G. V. Chudnovsky,*On the method of Thue–Siegel*, Ann. of Math. (2), 117 (1983), pp. 325–382.

[39]P. B. Cohen,*Perspectives de l’approximation diophantienne et de la transcendance*, 2003. Rankin memorial issues.

[40]R. Coleman and B. Mazur,*The eigencurve*, in Galois representations in arithmetic algebraic geometry (Durham, 1996), vol. 254 of London Math. Soc. Lecture Note Ser., CUP, Cambridge, 1998, pp. 1–113.

[41]P. Deligne,*Intégration sur un cycle évanescent*, Invent. Math., 76 (1984), pp. 129–143.

[42]J.-H. Evertse and K. Győry,*Unit equations in Diophantine number theory*, vol. 146 of Cambridge Studies in Advanced Mathematics, Cambridge University Press, Cambridge, 2015.

[43]N. I. Feldman,*An effective power sharpening of a theorem of Liouville*, Izv. Akad. Nauk SSSR Ser. Mat., 35 (1971), pp. 973–990.

[44]H. Furstenberg,*Algebraic functions over finite fields*, J. Algebra, 7 (1967), pp. 271–277.

[45]H. Furusho,*p-adic multiple zeta values. I.p-adic multiple polylogarithms and thep-adic KZ equation*, Invent. Math., 155 (2004), pp. 253–286.

[46]N. Gouillon,*Explicit lower bounds for linear forms in two logarithms*, J. Théor. Nombres Bordeaux, 18 (2006), pp. 125–146.

[47]K. Iwasawa,*Lectures onp-adicL-functions*, Annals of Mathematics Studies, No. 74, Princeton University Press, Princeton, NJ; University of Tokyo Press, Tokyo, 1972.

[48]C. G. J. Jacobi,*Untersuchungen über die Differentialgleichung der hypergeometrischen Reihe*, J. Reine Angew. Math., 56 (1859), pp. 149–165.

[49]M. Kontsevich and D. Zagier,*Periods*, in Mathematics unlimited—2001 and beyond, Springer, Berlin, 2001, pp. 771–808.

[50]L. Lai, J. Sprang, and W. Zudilin,*A note on the irrationality ofζ₂*(5), 2025. arXiv:2505.05005.

[51]M. Laurent,*Linear forms in two logarithms and interpolation determinants*, Acta Arith., 66 (1994), pp. 181–199.

[52]M. Laurent, M. Mignotte, and Y. Nesterenko,*Formes linéaires en deux logarithmes et déterminants* *d’interpolation*, J. Number Theory, 55 (1995), pp. 285–321.

[53]K. Mahler,*Ein Beweis des Thue–Siegelschen Satzes über die Approximation algebraischer Zahlen für* *binomische Gleichungen*, Math. Ann., 105 (1931), pp. 267–276.

[54]A. N. Parshin and I. R. Shafarevich,*Number theory. IV*, vol. 44 of Encyclopaedia of Mathematical Sciences, Springer-Verlag, Berlin, 1998. Transcendental Numbers,*by Naum I. Fel’dman and Yuri V.* *Nesterenko*, Translation by N. Koblitz.

[55]J.-P. Serre,*Quelques propriétés des groupes algébriques commutatifs*, Astérisque, 69–70 (1979), pp. 191–

202.
[56]C. L. Siegel,*Approximation algebraischer Zahlen*, Math. Z., 10 (1921), pp. 173–213.

[57]C. L. Siegel,*Die Gleichungax* *n* *−by* *n* =*c*, Math. Ann., 114 (1937), pp. 57–68.

[58]H. M. Stark,*Further advances in the theory of linear forms in logarithms*, in Diophantine approximation and its applications (Proc. Conf., Washington, D.C., 1972), Academic Press, 1973, pp. 255–293.

[59]A. van der Poorten,*A proof that Euler missed...Apéry’s proof of the irrationality ofζ*(3), Math. Intelligencer, 1 (1978/79), pp. 195–203. An informal report.

[60]C. Viola,*On Dyson’s lemma*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 12 (1985), pp. 105–135.

[61]M. Waldschmidt,*Minorations de combinaisons linéaires de logarithmes de nombres algébriques*, Canad. J. Math., 45 (1993), pp. 176–224.

[62]M. Waldschmidt,*Diophantine approximation on linear algebraic groups: Transcendence properties of* *the exponential function in several variables*, vol. 326 of Grundlehren der mathematischen Wissenschaften, Springer-Verlag, Berlin, 2000.

[63]G. Yamashita,*Bounds for the dimensions ofp-adic multipleL-value spaces*, Doc. Math., (2010), pp. 687–

723.
[64]G. Yamashita,*p-adic multiple zeta values,p-adic multipleL-values, and motivic Galois groups*, in Galois- Teichmüller theory and arithmetic geometry, vol. 63 of Adv. Stud. Pure Math., Math. Soc. Japan, Tokyo, 2012, pp. 629–658.

[65]K. Yu,*Linear forms inp-adic logarithms. II*, Compositio Math., 74 (1990), pp. 15–113.

[66]K. Yu,*p-adic logarithmic forms and group varieties. I*, J. Reine Angew. Math., 502 (1998), pp. 29–92.

[67]K. Yu,*p-adic logarithmic forms and group varieties. II*, Acta Arith., 89 (1999), pp. 337–378.

[68]K. Yu,*p-adic logarithmic forms and group varieties. III*, Forum Math., 19 (2007), pp. 187–280.

[69]U. Zannier, ed.,*On some applications of Diophantine approximations*, vol. 2 of Quaderni/Monographs, Edizioni della Normale, Pisa, 2014. A translation of Carl Ludwig Siegel’s “Über einige Anwendungen diophantischer Approximationen” by Clemens Fuchs, With a commentary and the article “Integral points on curves: Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier.
